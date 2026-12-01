#!/usr/bin/env python3
"""Resolve a paper stable identity to the already represented repository path.

This is intentionally read-only. Importers must run it before deciding between
create and update so a stale intended_path cannot create a duplicate paper.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import paper_identity
import paper_retirement_registry
import research_job_reconciliation


def query_record(args: argparse.Namespace) -> dict[str, Any]:
    row: dict[str, Any] = {}
    if args.canonical_id:
        row["canonical_id"] = args.canonical_id
    if args.arxiv_id:
        row["arxiv_id"] = args.arxiv_id
    if args.doi:
        row["doi"] = args.doi
    if args.openreview_id:
        row["openreview_id"] = args.openreview_id
    if args.source_url:
        row["source_url"] = args.source_url
    if args.title:
        row["title"] = args.title
    return row


def resolve(
    repo_root: Path,
    record: dict[str, Any],
    *,
    paper_index: dict[str, Any] | None = None,
    retirement_registry: dict[str, Any] | None = None,
) -> dict[str, Any]:
    stable_tokens = sorted(paper_identity.stable_identity_tokens(record))
    if not stable_tokens:
        raise ValueError(
            "stable paper identity required: canonical_id/arxiv_id/doi/"
            "openreview_id/source_url"
        )

    retired = paper_retirement_registry.find_retirement(
        repo_root, record, registry=retirement_registry
    )
    if retired is not None:
        return {
            "schema_version": 1,
            "status": "retired",
            "query_identifiers": sorted(paper_identity.record_identifiers(record)),
            "query_identity_tokens": stable_tokens,
            "paper_path": None,
            "canonical_id": retired["canonical_id"],
            "matched_identifiers": retired["verified_aliases"],
            "retirement_id": retired["retirement_id"],
            "retired_path": retired["original_path"],
        }

    index = (
        paper_index
        if paper_index is not None
        else research_job_reconciliation.build_paper_index(repo_root)
    )
    matches: dict[str, dict[str, Any]] = {}
    conflicts = index.get("token_conflicts") or {}
    by_token = index.get("by_token") or {}
    for token in stable_tokens:
        conflict = conflicts.get(token)
        if isinstance(conflict, list):
            for paper in conflict:
                if isinstance(paper, dict):
                    matches[str(paper["path"])] = paper
            continue
        paper = by_token.get(token)
        if paper is not None:
            matches[str(paper["path"])] = paper

    if len(matches) > 1:
        raise ValueError(
            "identity resolves to multiple represented paper paths: "
            + ", ".join(sorted(matches))
        )

    paper = next(iter(matches.values()), None)
    return {
        "schema_version": 1,
        "status": "represented" if paper is not None else "not_found",
        "query_identifiers": sorted(paper_identity.record_identifiers(record)),
        "query_identity_tokens": stable_tokens,
        "paper_path": paper.get("path") if paper else None,
        "canonical_id": paper.get("canonical_id") if paper else None,
        "matched_identifiers": paper.get("identifiers", []) if paper else [],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--canonical-id")
    parser.add_argument("--arxiv-id")
    parser.add_argument("--doi")
    parser.add_argument("--openreview-id")
    parser.add_argument("--source-url")
    parser.add_argument("--title")
    args = parser.parse_args()

    result = resolve(args.repo_root.resolve(), query_record(args))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Process ChatGPT Library artifacts copied into the GitHub import inbox.

The uploader is intentionally dumb: it copies completed Research Markdown or one
immutable Discovery-run JSON into .survey/import-inbox/pending/. This processor,
running on GitHub, owns the current-main decisions:

* resolve represented Research identities against the current checkout;
* audit/route new Research papers and update derived views;
* turn Discovery accept records into candidate_id_lookup schema-v3 prechecks;
* turn unrelated/borderline records into the canonical relevance-request lane;
* create Discovery submissions only from workflow-produced precheck results;
* retain blocked payloads in GitHub so the Library copy can be removed once the
  pending inbox copy itself has been verified.

The script is idempotent. Request/submission names are content-derived and
create-only in spirit; an existing file with different content is a hard error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import yaml


class LibraryFrontmatterLoader(yaml.SafeLoader):
    """Keep YAML dates/timestamps as strings, without altering bool/number tags.

    A bare `worker_completed_at` is a valid YAML timestamp and PyYAML otherwise
    converts it into datetime, which cannot be written into JSON receipts.
    Apply this loader only to Library Research metadata (not globally to YAML).
    """


LibraryFrontmatterLoader.add_constructor(
    "tag:yaml.org,2002:timestamp",
    lambda loader, node: loader.construct_scalar(node),
)


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import audit_metadata_coverage  # noqa: E402
import audit_paper_quality  # noqa: E402
import normalize_paper_japanese_terms  # noqa: E402
import paper_quality_gate  # noqa: E402
import refresh_under16kb_reaudit_queue as under16_reaudit  # noqa: E402
import paper_identity  # noqa: E402
import paper_retirement_registry  # noqa: E402
import paper_taxonomy  # noqa: E402
import research_job_reconciliation  # noqa: E402
import reference_relevance_ledger  # noqa: E402
import resolve_paper_identity  # noqa: E402
import survey  # noqa: E402


INBOX = Path(".survey/import-inbox")
PENDING_RESEARCH = INBOX / "pending/research"
PENDING_DISCOVERY = INBOX / "pending/discovery"
WAITING_DISCOVERY = INBOX / "waiting/discovery"
RETAINED_DISCOVERY_SOURCE = INBOX / "retained/discovery-source"
DISCOVERY_CHUNK_RECORDS = 20
BLOCKED_RESEARCH = INBOX / "blocked/research"
BLOCKED_DISCOVERY = INBOX / "blocked/discovery"
BLOCKED_DISCOVERY_PROVIDER = INBOX / "blocked/discovery-provider"
RESULT_RESEARCH = INBOX / "results/research"
RESULT_DISCOVERY = INBOX / "results/discovery"

REPAIR_QUEUE_ROOT = Path(".survey/repair-queue")
RETURNED_RESEARCH_QUEUE = REPAIR_QUEUE_ROOT / "returned-research.json"
RETURNED_RESEARCH_SYNC_STATE = REPAIR_QUEUE_ROOT / "returned-research-sync-state.json"
REPAIR_WORKERS = ("scheduled-chat-00", "scheduled-chat-30", "scheduled-chat-45")

PRECHECK_REQUESTS = Path(".survey/work-queue/discovery-precheck/requests")
PRECHECK_RESULTS = Path(".survey/work-queue/discovery-precheck/results")
RELEVANCE_REQUESTS = Path(".survey/work-queue/reference-curation/requests")
RELEVANCE_RESULTS = Path(".survey/work-queue/reference-curation/results")
DISCOVERY_SUBMISSIONS = Path(".survey/work-queue/submissions")
DISCOVERY_RESULTS = Path(".survey/work-queue/results")

SAFE_ID_RE = re.compile(r"[^A-Za-z0-9._-]+")
SAFE_SLUG_RE = re.compile(r"[^a-z0-9]+")
CLASSIFICATIONS = {"accept", "unrelated", "borderline"}

# Library Research frontmatter may contain a human-readable lineage name rather
# than the repository slug. Path selection is a GitHub-side responsibility, so
# map strong topic signals to the current canonical taxonomy here.
LINEAGE_KEYWORDS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("13-sparse-attention", ("sparse attention", "疎注意", "疎attention", "block sparse attention")),
    ("10-kv-cache-offload-recomputation", ("kv cache offload", "kv offload", "kv cache退避", "kv退避", "kv recomputation")),
    ("07-kv-cache-optimization-compression", ("kv cache", "kv-cache", "kv圧縮", "kv cache compression", "kv cache optimization")),
    ("03-expert-prefetch", ("expert prefetch", "expert-prefetch", "エキスパート先読み", "専門家先読み")),
    ("05-speculative-decoding-moe", ("speculative decoding", "speculative decode", "投機的デコード", "投機デコード")),
    ("12-moe-parallelism-communication", ("expert parallel", "all-to-all", "moe communication", "moe並列", "専門家並列")),
    ("06-moe-quantization-compression", ("moe quantization", "expert quantization", "expert compression", "moe量子化", "エキスパート量子化")),
    ("16-weight-quantization-compression", ("weight quantization", "weight compression", "weight-only", "重み量子化", "重み圧縮")),
    ("17-pim-near-data-acceleration", ("pim", "near-data", "near memory", "near-memory", "in-storage", "メモリ内処理", "メモリ近傍")),
    ("15-inference-simulation-emulation", ("simulation", "simulator", "emulation", "emulator", "シミュレーション", "エミュレーション")),
    ("19-inference-evaluation-benchmarking", ("benchmark", "workload diagnosis", "trace replay", "ベンチマーク", "性能診断")),
    ("14-agentic-inference-serving-runtime", ("agentic", "multi-agent", "agent serving", "エージェント推論", "エージェントサービング")),
    ("09-kernel-runtime-compilation", ("kernel", "compiler", "compilation", "jit", "カーネル", "コンパイラ")),
    ("11-llm-serving-scheduling-disaggregation", ("serving", "scheduler", "scheduling", "disaggregation", "サービング", "スケジューリング", "分離型")),
    ("08-edge-on-device-llm-systems", ("on-device", "edge device", "mobile", "オンデバイス", "エッジ")),
    ("02-adaptive-expert-computation-compression", ("expert pruning", "expert merging", "adaptive expert", "専門家枝刈り", "エキスパート枝刈り")),
    ("04-conditional-computation", ("conditional computation", "dynamic computation", "条件付き計算")),
    ("01-offload-hierarchical-memory", ("offload", "hierarchical memory", "tiered memory", "expert cache", "オフロード", "階層メモリ")),
)


def infer_inference_lineage(meta: dict[str, Any], repo_root: Path) -> str:
    """Resolve a Library paper's human or slug lineage to current GitHub taxonomy."""
    requested = str(meta.get("lineage") or "").strip()
    valid = set(paper_taxonomy.canonical_inference_lineages(repo_root))
    if requested in valid:
        return requested

    # Historical slug aliases are handled by the taxonomy helper.
    direct = paper_taxonomy.canonical_lineage(
        "inference",
        requested or paper_taxonomy.DEFAULT_INFERENCE_LINEAGE,
        repo_root=repo_root,
    )
    if requested and direct != paper_taxonomy.DEFAULT_INFERENCE_LINEAGE and direct in valid:
        return direct

    topics = meta.get("topics")
    if isinstance(topics, list):
        topic_text = " ".join(str(item) for item in topics)
    else:
        topic_text = str(topics or "")
    haystack = " ".join(
        [
            requested,
            str(meta.get("title") or ""),
            str(meta.get("summary") or ""),
            topic_text,
        ]
    ).casefold()
    for lineage, needles in LINEAGE_KEYWORDS:
        if lineage in valid and any(needle.casefold() in haystack for needle in needles):
            return lineage
    return paper_taxonomy.DEFAULT_INFERENCE_LINEAGE


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def write_text_if_absent(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        existing = path.read_text(encoding="utf-8")
        if existing != content:
            raise RuntimeError(f"immutable path collision: {path}")
        return
    path.write_text(content, encoding="utf-8")


def _receipt_json_default(value: Any) -> str:
    """Serialize dated metadata defensively, including nested YAML metadata.

    LibraryFrontmatterLoader avoids datetime objects on Research input. This
    boundary also protects results from legacy metadata or future callers.
    Unknown objects still fail instead of being silently stringified.
    """
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def receipt_json(payload: dict[str, Any]) -> str:
    return json.dumps(
        payload, ensure_ascii=False, indent=2, sort_keys=False,
        default=_receipt_json_default,
    ) + "\n"


def write_json_if_absent(path: Path, payload: dict[str, Any]) -> None:
    write_text_if_absent(
        path,
        receipt_json(payload),
    )


def replace_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(
        receipt_json(payload),
        encoding="utf-8",
    )
    tmp.replace(path)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def repo_relative(path: Path, repo_root: Path) -> str:
    """Return a stable repository-relative POSIX path for relative or absolute Paths."""
    path = Path(path)
    if path.is_absolute():
        return path.relative_to(repo_root).as_posix()
    return path.as_posix()


def source_token(path: Path) -> str:
    digest = sha256_bytes(path.read_bytes())
    stem = SAFE_ID_RE.sub("-", path.stem).strip("-.")[:48] or "artifact"
    return f"{stem}-{digest[:12]}"


def result_filename(path: Path) -> str:
    """Stable result name derived from the uploader's unique inbox filename."""
    stem = SAFE_ID_RE.sub("-", path.stem).strip("-.")[:160] or "artifact"
    return stem + ".json"


def parse_frontmatter(text: str) -> dict[str, Any]:
    if not text.startswith("---\n"):
        raise ValueError("Research Markdown requires YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("Research Markdown frontmatter is not closed")
    meta = yaml.load(parts[1], Loader=LibraryFrontmatterLoader)
    if not isinstance(meta, dict):
        raise ValueError("Research Markdown frontmatter must be a mapping")
    return meta


def normalize_research_audit_metadata(text: str, meta: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Add structural audit placeholders without claiming that an audit occurred."""
    additions: list[str] = []
    normalized = dict(meta)
    if "last_audited" not in normalized:
        normalized["last_audited"] = None
        additions.append("last_audited: null")
    if "audit_version" not in normalized:
        normalized["audit_version"] = 0
        additions.append("audit_version: 0")
    if not additions:
        return text, normalized

    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("Research Markdown frontmatter is not closed")
    frontmatter = parts[1].rstrip("\n") + "\n" + "\n".join(additions) + "\n"
    return "---" + frontmatter + "---" + parts[2], normalized


def normalize_library_research_japanese(text: str) -> tuple[str, bool]:
    """Conservatively repair bare generic English before the Japanese-ratio gate.

    Library Research workers are not required to run the mechanical Japanese-ratio
    counter.  The publication side owns this repair step, so reuse the same
    conservative normalizer used by maintenance while preserving URLs, code, named
    systems, and reference sections.
    """
    meta, front, body = normalize_paper_japanese_terms.split_frontmatter(text)
    if not meta:
        return text, False

    body_new = normalize_paper_japanese_terms.normalize_body(body)
    list_summary_new: str | None = None
    current_summary = meta.get("list_summary")
    if isinstance(current_summary, str) and current_summary.strip():
        candidate_summary = normalize_paper_japanese_terms.replace_generic_terms(current_summary)
        if candidate_summary != current_summary:
            list_summary_new = candidate_summary

    try:
        normalized = normalize_paper_japanese_terms.render(
            front,
            body_new,
            list_summary_new,
        )
    except ValueError:
        # A non-scalar list_summary should not prevent body repair.
        normalized = normalize_paper_japanese_terms.render(front, body_new)
    return normalized, normalized != text


def research_metadata_failures(source: Path, meta: dict[str, Any], repo_root: Path) -> list[str]:
    failures = list(audit_metadata_coverage.findings(source, repo_root))
    for key in ("list_summary", "worker_completed_at", "worker_run_key"):
        value = meta.get(key)
        if value is None or (isinstance(value, str) and not value.strip()):
            failures.append(key)

    published = str(meta.get("published") or "").strip()
    if published and not re.fullmatch(r"\d{4}-\d{2}(?:-\d{2})?", published):
        failures.append("published:format")

    canonical = str(meta.get("canonical_id") or "").strip().casefold()
    source_url = str(meta.get("source") or "").strip().casefold()
    is_arxiv = canonical.startswith("arxiv:") or "arxiv.org/" in source_url
    if is_arxiv:
        if not str(meta.get("arxiv_id") or "").strip():
            failures.append("arxiv_id")
        categories = meta.get("arxiv_categories")
        if not isinstance(categories, dict):
            failures.extend(("arxiv_categories.primary", "arxiv_categories.cross_list"))
        else:
            if not str(categories.get("primary") or "").strip():
                failures.append("arxiv_categories.primary")
            if "cross_list" not in categories or not isinstance(categories.get("cross_list"), list):
                failures.append("arxiv_categories.cross_list")

    return sorted(set(str(item) for item in failures))


def publication_year(meta: dict[str, Any]) -> str:
    published = str(meta.get("published") or "")
    match = re.search(r"\b(19\d{2}|20\d{2})\b", published)
    if match:
        return match.group(1)
    for value in (meta.get("arxiv_id"), meta.get("canonical_id"), meta.get("source")):
        match = re.search(r"(?:arXiv:|arxiv\.org/(?:abs|html|pdf)/)?(\d{2})(\d{2})\.\d{4,5}", str(value or ""), re.I)
        if match:
            return str(2000 + int(match.group(1)))
    return "unknown"


def paper_filename(meta: dict[str, Any]) -> str:
    canonical_id = str(meta.get("canonical_id") or "").strip()
    arxiv_id = str(meta.get("arxiv_id") or "").strip()
    if not arxiv_id:
        match = re.search(r"arXiv:(\d{4}\.\d{4,5})", canonical_id, re.I)
        if match:
            arxiv_id = match.group(1)
    ident = arxiv_id if arxiv_id else hashlib.sha256(canonical_id.encode("utf-8")).hexdigest()[:12]
    title = str(meta.get("title") or "paper").casefold()
    slug = SAFE_SLUG_RE.sub("-", title).strip("-")[:72] or "paper"
    return f"{publication_year(meta)}-{ident}-{slug}.md"


def block_payload(source: Path, target_dir: Path) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / source.name
    if target.exists():
        if target.read_bytes() == source.read_bytes():
            source.unlink(missing_ok=True)
            return target
        target = target_dir / f"{source.stem}-{sha256_bytes(source.read_bytes())[:12]}{source.suffix}"
    source.replace(target)
    return target


def _retryable_precheck_provenance_failure(repo_root: Path, failure_id: str) -> bool:
    result_path = repo_root / DISCOVERY_RESULTS / f"{failure_id}.json"
    if not result_path.is_file():
        return False
    try:
        payload = read_json(result_path)
    except Exception:
        return False
    return (
        payload.get("ok") is False
        and payload.get("retryable") is True
        and str(payload.get("error_code") or "") == "discovery_precheck_required"
    )


def recover_candidate_provider_gap_blocks(repo_root: Path) -> int:
    """Requeue historical Discovery runs blocked only by candidate-level lookup gaps.

    Older importer revisions treated one provider_error/provider_unresolved candidate
    as a failure of the whole Library Discovery artifact. Requeue those artifacts once
    so the current importer can publish the successfully resolved candidates and retain
    only the unresolved candidate subset. Infrastructure/submission failures are not
    recovered here.
    """
    recovered = 0
    results_root = repo_root / RESULT_DISCOVERY
    blocked_root = repo_root / BLOCKED_DISCOVERY
    pending_root = repo_root / PENDING_DISCOVERY
    waiting_root = repo_root / WAITING_DISCOVERY
    pending_root.mkdir(parents=True, exist_ok=True)

    if not results_root.is_dir():
        return 0

    for result_path in sorted(results_root.glob("*.json")):
        try:
            result = read_json(result_path)
        except Exception:
            continue
        if str(result.get("status") or "") != "blocked_downstream":
            continue
        failures = result.get("failures")
        if not isinstance(failures, list) or not failures:
            continue
        failure_ids = {
            str(item).strip()
            for item in failures
            if isinstance(item, str) and item.strip()
        }
        if not failure_ids:
            continue

        retained = result.get("retained_payload")
        if not isinstance(retained, str) or not retained.strip():
            continue
        source = repo_root / retained
        if not source.is_file() or blocked_root not in source.parents:
            continue
        try:
            payload = read_json(source)
            accepts = [
                record
                for record in discovery_records(payload)
                if record.get("classification") == "accept"
            ]
        except Exception:
            continue
        candidate_ids = {
            preferred_candidate_id(record) or str(record.get("canonical_id") or "").strip()
            for record in accepts
        }
        candidate_ids.discard("")
        if not failure_ids.issubset(candidate_ids):
            continue

        retry_tag = hashlib.sha256(
            result_path.relative_to(repo_root).as_posix().encode("utf-8")
        ).hexdigest()[:12]
        retry_name = f"retry-provider-gap-{retry_tag}--{source.name}"
        retry_pending = pending_root / retry_name
        retry_waiting = waiting_root / retry_name
        retry_result = results_root / result_filename(Path(retry_name))

        if retry_result.is_file():
            continue
        if retry_pending.is_file():
            if retry_pending.read_bytes() != source.read_bytes():
                raise RuntimeError(f"retry payload collision: {retry_pending}")
            continue
        if retry_waiting.is_file():
            if retry_waiting.read_bytes() != source.read_bytes():
                raise RuntimeError(f"retry payload collision: {retry_waiting}")
            continue

        retry_pending.write_bytes(source.read_bytes())
        recovered += 1

    return recovered


def recover_provider_gap_alias_blocks(repo_root: Path) -> int:
    """Retry candidate-level provider gaps when a better stable alias is available."""
    recovered = 0
    blocked_root = repo_root / BLOCKED_DISCOVERY_PROVIDER
    pending_root = repo_root / PENDING_DISCOVERY
    waiting_root = repo_root / WAITING_DISCOVERY
    results_root = repo_root / RESULT_DISCOVERY
    pending_root.mkdir(parents=True, exist_ok=True)

    if not blocked_root.is_dir():
        return 0

    for source in sorted(blocked_root.glob("*.json")):
        try:
            payload = read_json(source)
            records = discovery_records(payload)
        except Exception:
            continue

        old_ids = {
            str(value).strip()
            for value in (payload.get("provider_gap_ids") or [])
            if isinstance(value, str) and value.strip()
        }
        retry_records: list[dict[str, Any]] = []
        for record in records:
            preferred = preferred_candidate_id(record)
            if preferred and preferred not in old_ids:
                retry_records.append(record)
        if not retry_records:
            continue

        retry_tag = hashlib.sha256(
            source.relative_to(repo_root).as_posix().encode("utf-8")
        ).hexdigest()[:12]
        retry_name = f"retry-provider-alias-{retry_tag}--{source.name}"
        retry_pending = pending_root / retry_name
        retry_waiting = waiting_root / retry_name
        retry_result = results_root / result_filename(Path(retry_name))
        if retry_result.is_file():
            continue

        retry_payload = dict(payload)
        retry_payload["records"] = retry_records
        retry_payload["record_count"] = len(retry_records)
        parent = str(payload.get("parent_run_key") or payload.get("run_key") or source.stem)
        retry_payload["parent_run_key"] = parent
        retry_payload["run_key"] = f"{parent}::provider-alias-retry"
        retry_payload["provider_alias_retry_from"] = repo_relative(source, repo_root)

        text = json.dumps(retry_payload, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
        if retry_pending.is_file():
            if retry_pending.read_text(encoding="utf-8") != text:
                raise RuntimeError(f"retry payload collision: {retry_pending}")
            continue
        if retry_waiting.is_file():
            if retry_waiting.read_text(encoding="utf-8") != text:
                raise RuntimeError(f"retry payload collision: {retry_waiting}")
            continue
        retry_pending.write_text(text, encoding="utf-8")
        recovered += 1

    return recovered


def recover_retryable_precheck_provenance_blocks(repo_root: Path) -> int:
    """Requeue Library Discovery payloads blocked only by invalid precheck provenance.

    Historical failed submissions/results stay immutable. The retained original
    Library payload is copied to a deterministic retry inbox name, which creates
    a fresh content-derived precheck/submission lineage. A terminal retry result
    suppresses future requeue attempts.
    """
    recovered = 0
    results_root = repo_root / RESULT_DISCOVERY
    blocked_root = repo_root / BLOCKED_DISCOVERY
    pending_root = repo_root / PENDING_DISCOVERY
    waiting_root = repo_root / WAITING_DISCOVERY
    pending_root.mkdir(parents=True, exist_ok=True)

    if not results_root.is_dir():
        return 0

    for result_path in sorted(results_root.glob("*.json")):
        try:
            result = read_json(result_path)
        except Exception:
            continue
        if str(result.get("status") or "") != "blocked_downstream":
            continue
        failures = result.get("failures")
        if not isinstance(failures, list) or not failures:
            continue
        failure_ids = [str(item) for item in failures if isinstance(item, str) and item.strip()]
        if not failure_ids or not all(
            _retryable_precheck_provenance_failure(repo_root, failure_id)
            for failure_id in failure_ids
        ):
            continue

        retained = result.get("retained_payload")
        if not isinstance(retained, str) or not retained.strip():
            continue
        source = repo_root / retained
        if not source.is_file() or blocked_root not in source.parents:
            continue

        retry_tag = hashlib.sha256(
            result_path.relative_to(repo_root).as_posix().encode("utf-8")
        ).hexdigest()[:12]
        retry_name = f"retry-precheck-{retry_tag}--{source.name}"
        retry_pending = pending_root / retry_name
        retry_waiting = waiting_root / retry_name
        retry_result = results_root / result_filename(Path(retry_name))

        if retry_result.is_file():
            continue
        if retry_pending.is_file():
            if retry_pending.read_bytes() != source.read_bytes():
                raise RuntimeError(f"retry payload collision: {retry_pending}")
            continue
        if retry_waiting.is_file():
            if retry_waiting.read_bytes() != source.read_bytes():
                raise RuntimeError(f"retry payload collision: {retry_waiting}")
            continue

        retry_pending.write_bytes(source.read_bytes())
        recovered += 1

    return recovered


def repair_owner(canonical_id: str) -> str:
    """Assign one returned paper to exactly one Scheduled worker, stably."""
    digest = hashlib.sha256(canonical_id.encode("utf-8")).digest()
    return REPAIR_WORKERS[digest[0] % len(REPAIR_WORKERS)]


def _proven_existing_duplicate(repo_root: Path, canonical_id: str, failures: list[Any]) -> bool:
    """Suppress only proven 100% duplicates already represented on main.

    Some historical blocked source files were moved/removed, but the receipt
    records that their body exactly matched the already-published paper.
    Merely having a paper with the same identity is NOT sufficient.
    """
    for failure in failures:
        if not isinstance(failure, str) or "(100.0%) が完全一致" not in failure:
            continue
        match = re.search(
            r"^長文定型文の再利用を検出:\s+(papers/(?:inference|training|survey)/[^\s]+\.md)\s+と\s+\d+\s+段落\s*/\s*\d+\s*文字\s+\(100\.0%\)\s+が完全一致",
            failure,
        )
        if not match:
            continue
        published = (repo_root / match.group(1)).resolve()
        # A historical duplicate can later be replaced by a "# Moved" stub.
        # Follow only the repository's exact moved-paper format, and still
        # require the destination's canonical ID to match before suppressing.
        for _ in range(4):
            if not published.is_relative_to(repo_root.resolve()) or not published.is_file():
                break
            try:
                published_text = published.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                break
            if published_text.lstrip().startswith("# Moved"):
                redirect = re.fullmatch(
                    r"# Moved\s+This paper record moved to "
                    r"(papers/(?:inference|training|survey)/[^\s]+\.md)\.",
                    published_text.strip(),
                )
                if redirect is None:
                    break
                published = (repo_root / redirect.group(1)).resolve()
                continue
            try:
                meta = parse_frontmatter(published_text)
            except ValueError:
                break
            if str(meta.get("canonical_id") or "").strip().casefold() == canonical_id.casefold():
                return True
            break
    return False


def _apply_receipt(
    identities: dict[str, Any],
    imported_paths: dict[str, list[str]],
    result: dict[str, Any],
    filename: str,
) -> None:
    """Fold one import receipt into the returned-queue aggregates.

    Mirrors the legacy full-scan filter exactly: only blocked_quality,
    imported, and already_represented receipts contribute; the newest
    receipt per canonical identity (by processed_at, then filename) wins.
    """
    canonical_id = str(result.get("canonical_id") or "").strip()
    status = str(result.get("status") or "").strip()
    if not canonical_id or status not in {
        "blocked_quality",
        "imported",
        "already_represented",
    }:
        return
    slot = identities.setdefault(
        canonical_id,
        {"order": None, "status": None, "result": None, "return_count": 0},
    )
    if status == "blocked_quality":
        slot["return_count"] = int(slot.get("return_count") or 0) + 1
    elif status == "imported":
        imported_paths.setdefault(canonical_id.casefold(), []).append(
            str(result.get("paper_path") or "").strip()
        )
    order_key = (str(result.get("processed_at") or ""), filename)
    if slot.get("order") is None or order_key > tuple(slot["order"]):
        slot["order"] = list(order_key)
        slot["status"] = status
        slot["result"] = result if status == "blocked_quality" else None


def _scan_all_receipts(
    results_root: Path,
) -> tuple[dict[str, Any], dict[str, list[str]]]:
    identities: dict[str, Any] = {}
    imported_paths: dict[str, list[str]] = {}
    if results_root.is_dir():
        for result_path in sorted(results_root.glob("*.json")):
            try:
                result = read_json(result_path)
            except Exception:
                continue
            _apply_receipt(identities, imported_paths, result, result_path.name)
    return identities, imported_paths


def _git_stdout(repo_root: Path, args: list[str]) -> str | None:
    try:
        proc = subprocess.run(
            ["git", *args], cwd=repo_root, capture_output=True, timeout=180
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    try:
        return proc.stdout.decode("utf-8")
    except UnicodeDecodeError:
        return None


def _changed_receipt_names(repo_root: Path, base: str, head: str) -> set[str] | None:
    """Receipt filenames changed between two commits, or None if the diff
    cannot be trusted (base is not an ancestor of head, git failure, ...)."""
    try:
        proc = subprocess.run(
            ["git", "merge-base", "--is-ancestor", base, head],
            cwd=repo_root,
            capture_output=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    out = _git_stdout(
        repo_root,
        ["diff", "--name-only", base, head, "--", RESULT_RESEARCH.as_posix()],
    )
    if out is None:
        return None
    return {Path(line).name for line in out.splitlines() if line.strip()}


def _returned_sync_state_fresh(state: dict[str, Any]) -> bool:
    raw = state.get("last_full_scan_at")
    if not isinstance(raw, str) or not raw:
        return False
    try:
        scanned_at = datetime.fromisoformat(raw)
    except ValueError:
        return False
    if scanned_at.tzinfo is None:
        return False
    age = datetime.now(timezone.utc) - scanned_at
    return age.total_seconds() < 7 * 24 * 3600


def _load_returned_sync_aggregates(
    repo_root: Path, results_root: Path, listing: list[str]
) -> tuple[dict[str, Any], dict[str, list[str]], dict[str, Any] | None, str | None, bool]:
    """Return (identities, imported_paths, previous_state, head, full_scan).

    Incremental path: reuse the aggregates persisted by the previous sync
    and re-read only receipts that are new in the working tree (including
    the ones process_research just wrote, still uncommitted) or changed in
    git since the recorded base commit. Any doubt — missing/corrupt state,
    a deleted receipt, a non-ancestor base (history rewrite), a state older
    than a week, or git being unavailable — falls back to a full scan.
    """
    head_out = _git_stdout(repo_root, ["rev-parse", "HEAD"])
    head = head_out.splitlines()[0].strip() if head_out and head_out.splitlines() else None

    state: dict[str, Any] | None = None
    try:
        loaded = read_json(repo_root / RETURNED_RESEARCH_SYNC_STATE)
        if (
            loaded.get("schema_version") == 1
            and isinstance(loaded.get("identities"), dict)
            and isinstance(loaded.get("imported_paper_paths"), dict)
            and isinstance(loaded.get("known_files"), list)
        ):
            state = loaded
    except Exception:
        state = None

    if state is not None and head is not None:
        known = {str(name) for name in state["known_files"]}
        listing_set = set(listing)
        base = state.get("base_commit")
        changed: set[str] | None = None
        if (
            isinstance(base, str)
            and base
            and not (known - listing_set)
            and _returned_sync_state_fresh(state)
        ):
            changed = set() if base == head else _changed_receipt_names(repo_root, base, head)
        if changed is not None:
            identities = state["identities"]
            imported_paths = {
                str(key): [str(v) for v in values]
                for key, values in state["imported_paper_paths"].items()
                if isinstance(values, list)
            }
            candidates = (listing_set - known) | (changed & listing_set)
            for name in sorted(candidates):
                try:
                    result = read_json(results_root / name)
                except Exception:
                    continue
                _apply_receipt(identities, imported_paths, result, name)
            return identities, imported_paths, state, head, False

    identities, imported_paths = _scan_all_receipts(results_root)
    return identities, imported_paths, state, head, True


def _returned_queue_entries(
    repo_root: Path,
    identities: dict[str, Any],
    imported_paths: dict[str, list[str]],
) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for canonical_id, slot in identities.items():
        if slot.get("status") != "blocked_quality":
            continue
        result = slot.get("result") or {}
        if _proven_existing_duplicate(repo_root, canonical_id, list(result.get("failures") or [])):
            continue
        # An older successful import can still win over a later failed duplicate
        # submission. Require BOTH an imported receipt and the same canonical
        # paper still present on main; identity alone or a stale receipt is unsafe.
        already_imported = False
        for raw_path in imported_paths.get(canonical_id.casefold(), []):
            if not raw_path.startswith(("papers/inference/", "papers/training/", "papers/survey/")):
                continue
            published = (repo_root / raw_path).resolve()
            if not published.is_relative_to(repo_root.resolve()) or not published.is_file():
                continue
            try:
                published_id = str(parse_frontmatter(published.read_text(encoding="utf-8")).get("canonical_id") or "").strip()
            except (OSError, UnicodeError, ValueError):
                continue
            if published_id.casefold() == canonical_id.casefold():
                already_imported = True
                break
        if already_imported:
            continue
        blocked_path = str(result.get("blocked_path") or "").strip() or None
        title = None
        source_url = None
        if blocked_path:
            blocked_file = repo_root / blocked_path
            if blocked_file.is_file():
                try:
                    meta = parse_frontmatter(blocked_file.read_text(encoding="utf-8"))
                    title = str(meta.get("title") or "").strip() or None
                    source_url = str(meta.get("source") or "").strip() or None
                except Exception:
                    pass
        # Older blocked payload files can be removed after a failed import.
        # Do not repeatedly fetch an obsolete 404 as if it were the primary
        # paper. Reconstruct only deterministic canonical landing URLs.
        if source_url is None:
            if canonical_id.startswith("arXiv:"):
                source_url = "https://arxiv.org/abs/" + canonical_id.split(":", 1)[1]
            elif canonical_id.startswith("DOI:"):
                source_url = "https://doi.org/" + canonical_id.split(":", 1)[1]
            elif canonical_id.startswith("OpenReview:"):
                source_url = "https://openreview.net/forum?id=" + canonical_id.split(":", 1)[1]
        entries.append(
            {
                "canonical_id": canonical_id,
                "title": title,
                "source_url": source_url,
                "returned_at": result.get("processed_at"),
                "return_count": int(slot.get("return_count") or 1),
                "assigned_worker": repair_owner(canonical_id),
                "reason": "blocked_quality",
                "failures": list(result.get("failures") or []),
                "quality_metrics": result.get("quality_metrics"),
                "blocked_path": blocked_path,
                "import_result_path": (RESULT_RESEARCH / str(slot["order"][1])).as_posix(),
                "worker_run_key": result.get("worker_run_key"),
            }
        )

    entries.sort(
        key=lambda row: (
            str(row.get("returned_at") or ""),
            str(row.get("canonical_id") or ""),
        )
    )
    return entries


def sync_returned_research_queue(repo_root: Path) -> dict[str, Any]:
    """Rebuild the durable returned-Research queue from import receipts.

    The newest terminal Research receipt for each canonical identity wins.
    Only identities whose newest relevant receipt is blocked_quality remain
    in the queue. A later imported or already_represented receipt removes
    the identity automatically.

    Receipt aggregates are persisted in a sync-state file so steady-state
    runs re-read only new or git-changed receipts instead of parsing every
    receipt twice per workflow run; a full scan still runs whenever the
    state cannot be trusted and at least weekly (see
    _load_returned_sync_aggregates). The produced queue is unchanged.
    """
    results_root = repo_root / RESULT_RESEARCH
    listing = (
        sorted(p.name for p in results_root.glob("*.json"))
        if results_root.is_dir()
        else []
    )
    identities, imported_paths, previous_state, head, full_scan = (
        _load_returned_sync_aggregates(repo_root, results_root, listing)
    )
    entries = _returned_queue_entries(repo_root, identities, imported_paths)

    policy = {
        "priority": "before normal Research/Discovery work",
        "assignment": "sha256(canonical_id)[0] mod 3",
        "workers": list(REPAIR_WORKERS),
        "completion": "removed after a later imported/already_represented receipt, or an earlier imported receipt verified against a published paper of the same canonical_id",
    }

    new_state = {
        "schema_version": 1,
        "base_commit": head,
        "last_full_scan_at": now() if full_scan else previous_state.get("last_full_scan_at"),
        "known_files": listing,
        "identities": identities,
        "imported_paper_paths": imported_paths,
    }
    if new_state != previous_state:
        replace_json(repo_root / RETURNED_RESEARCH_SYNC_STATE, new_state)

    queue_path = repo_root / RETURNED_RESEARCH_QUEUE
    if queue_path.is_file():
        try:
            existing = read_json(queue_path)
        except Exception:
            existing = {}
        if (
            existing.get("schema_version") == 1
            and existing.get("artifact_type") == "returned_research_queue"
            and existing.get("policy") == policy
            and existing.get("count") == len(entries)
            and existing.get("entries") == entries
        ):
            return existing

    payload = {
        "schema_version": 1,
        "artifact_type": "returned_research_queue",
        "generated_at": now(),
        "policy": policy,
        "count": len(entries),
        "entries": entries,
    }
    replace_json(queue_path, payload)
    return payload


def research_quality_metrics(audit: Any) -> dict[str, Any]:
    """Persist the deterministic explanation-floor measurements in receipts."""
    return {
        "quality_gate_version": getattr(audit, "quality_gate_version", None),
        "body_chars": getattr(audit, "prose_chars", 0),
        "body_paragraphs": getattr(audit, "paragraphs", 0),
        "method_chars": getattr(audit, "method_chars", 0),
        "method_paragraphs": getattr(audit, "method_paragraphs", 0),
        "evaluation_chars": getattr(audit, "evaluation_chars", 0),
        "limitation_chars": getattr(audit, "limitation_chars", 0),
        "insufficiency_flags": list(getattr(audit, "insufficiency_flags", []) or []),
    }


def verify_reaudit_blob_sha(source_bytes: bytes, expected: str) -> tuple[bool, bool]:
    """Match Git SHA or the legacy escaped-NUL hash from older re-audit queues.

    The legacy value still hashes the *exact* source bytes. This narrowly scoped
    compatibility path prevents already completed reviews from being discarded;
    new queue entries always store genuine Git blob SHAs.
    Returns (matches_current_bytes, used_legacy_encoding).
    """
    if not expected:
        return False, False
    if expected == under16_reaudit.git_blob_sha(source_bytes):
        return True, False
    legacy_header = f"blob {len(source_bytes)}".encode("ascii") + bytes((92, 48))
    legacy_hash = hashlib.sha1(legacy_header + source_bytes).hexdigest()
    return expected == legacy_hash, expected == legacy_hash


def is_reaudit_research_source(source: Path) -> bool:
    """Prioritize semantic re-audits without bypassing the normal import gates.

    Only inspect frontmatter for scheduling. Full YAML parsing, identity,
    content hashes and quality checks still run inside process_research().
    """
    try:
        with source.open("r", encoding="utf-8") as stream:
            if stream.readline().strip() != "---":
                return False
            for line in stream:
                if line.strip() == "---":
                    break
                if re.match(r"^\s*under16kb_reaudit_target_path\s*:\s*\S", line):
                    return True
    except (OSError, UnicodeError):
        return False
    return False


def select_research_sources(
    sources: list[Path],
    max_items: int | None,
    max_reaudit: int | None,
) -> list[Path]:
    """Reserve independent slots for re-audits and ordinary Research intake.

    With max_reaudit=None retain the historical global cap (API compatibility).
    With an explicit quota, process up to max_reaudit re-audits plus max_items
    ordinary papers. Neither queue can starve the other.
    """
    sources = sorted(sources)
    if max_reaudit is None:
        return sources[:max(0, max_items)] if max_items is not None else sources
    if max_reaudit < 0:
        raise ValueError("max_reaudit must be non-negative")
    reaudit = []
    ordinary = []
    for source in sources:
        (reaudit if is_reaudit_research_source(source) else ordinary).append(source)
    if max_items is not None:
        ordinary = ordinary[:max(0, max_items)]
    return reaudit[:max_reaudit] + ordinary


def _candidate_improves_existing_paper(
    repo_root: Path,
    existing_path: Path,
    new_raw: str,
    new_audit: Any,
) -> tuple[bool, dict[str, Any]]:
    """Return whether a resubmitted Research summary expands the existing paper."""
    if getattr(new_audit, "status", "FAIL") == "FAIL":
        return False, {"reason": "new_audit_failed"}
    old_bytes = existing_path.stat().st_size
    new_bytes = len(new_raw.encode("utf-8"))
    new_body = int(getattr(new_audit, "body_chars", 0) or 0)
    new_detail = (
        int(getattr(new_audit, "method_chars", 0) or 0)
        + int(getattr(new_audit, "evaluation_chars", 0) or 0)
        + int(getattr(new_audit, "limitation_chars", 0) or 0)
    )
    try:
        old_raw = existing_path.read_text(encoding="utf-8")
        old_audit = paper_quality_gate.inspect_rendered_paper(
            repo_root,
            repo_relative(existing_path, repo_root),
            old_raw,
        )
        old_body = int(getattr(old_audit, "body_chars", 0) or 0)
        old_detail = (
            int(getattr(old_audit, "method_chars", 0) or 0)
            + int(getattr(old_audit, "evaluation_chars", 0) or 0)
            + int(getattr(old_audit, "limitation_chars", 0) or 0)
        )
    except Exception:
        old_body = 0
        old_detail = 0

    improves = (new_body > old_body) or (
        new_body >= old_body and (new_bytes > old_bytes or new_detail > old_detail)
    )
    return improves, {
        "old_bytes": old_bytes,
        "new_bytes": new_bytes,
        "old_body_chars": old_body,
        "new_body_chars": new_body,
        "old_detail_chars": old_detail,
        "new_detail_chars": new_detail,
    }


def process_research(
    repo_root: Path,
    max_items: int | None = None,
    *,
    max_reaudit: int | None = None,
    defer_reaudit_queue_refresh: bool = False,
) -> tuple[int, int]:
    imported = 0
    terminal = 0
    PENDING_RESEARCH.mkdir(parents=True, exist_ok=True)

    sources = select_research_sources(
        list(PENDING_RESEARCH.glob("*.md")), max_items, max_reaudit
    )
    paper_index = (
        research_job_reconciliation.build_paper_index(repo_root)
        if sources
        else None
    )
    retirement_registry = (
        paper_retirement_registry.load_registry(repo_root)
        if sources
        else None
    )
    for source in sources:
        token = source_token(source)
        result_path = RESULT_RESEARCH / result_filename(source)
        raw = source.read_text(encoding="utf-8")
        payload_hash = sha256_bytes(raw.encode("utf-8"))

        try:
            meta = parse_frontmatter(raw)
            raw, meta = normalize_research_audit_metadata(raw, meta)
            metadata_failures = research_metadata_failures(source, meta, repo_root)
            if metadata_failures:
                blocked_path = block_payload(source, BLOCKED_RESEARCH)
                replace_json(
                    result_path,
                    {
                        "schema_version": 1,
                        "artifact_type": "research",
                        "status": "blocked_metadata",
                        "source_sha256": payload_hash,
                        "blocked_path": repo_relative(blocked_path, repo_root),
                        "canonical_id": meta.get("canonical_id"),
                        "worker_completed_at": meta.get("worker_completed_at"),
                        "worker_run_key": meta.get("worker_run_key"),
                        "failures": metadata_failures,
                        "processed_at": now(),
                    },
                )
                terminal += 1
                continue

            audit = paper_quality_gate.inspect_rendered_paper(
                repo_root,
                repo_relative(source, repo_root),
                raw,
            )
            reaud_target = str(meta.get("under16kb_reaudit_target_path") or "").strip()
            japanese_normalized = False
            if audit.status == "FAIL" and any(
                str(reason).startswith("日本語比率 ") for reason in audit.failures
            ):
                normalized_raw, changed = normalize_library_research_japanese(raw)
                if changed:
                    normalized_audit = paper_quality_gate.inspect_rendered_paper(
                        repo_root,
                        repo_relative(source, repo_root),
                        normalized_raw,
                    )
                    if normalized_audit.japanese_ratio > audit.japanese_ratio:
                        raw = normalized_raw
                        audit = normalized_audit
                        meta = parse_frontmatter(raw)
                        reaud_target = str(
                            meta.get("under16kb_reaudit_target_path") or ""
                        ).strip()
                        japanese_normalized = True
                        # Persist the GitHub-side mechanical repair so a remaining
                        # block is recoverable from the repaired durable payload.
                        source.write_text(raw, encoding="utf-8")

            if reaud_target:
                # The dedicated under-16KB lane has a stricter >=80% Japanese
                # requirement and a survey-aware explanation policy.  Remove only
                # the generic explanation-floor failures; all publication-integrity
                # and boilerplate failures stay active.
                audit.failures = [
                    reason
                    for reason in audit.failures
                    if not str(reason).startswith("説明不足トリガー:")
                ]
                for reason in under16_reaudit.reaudit_failures(audit, reaud_target):
                    if reason not in audit.failures:
                        audit.failures.append(reason)
                audit.status = (
                    "FAIL"
                    if audit.failures
                    else ("WARN" if audit.warnings else "PASS")
                )

            record = dict(meta)
            record.setdefault("source_url", meta.get("source"))
            resolution = resolve_paper_identity.resolve(
                repo_root,
                record,
                paper_index=paper_index,
                retirement_registry=retirement_registry,
            )
            if (
                audit.status == "FAIL"
                and resolution.get("status") == "represented"
                and resolution.get("paper_path")
            ):
                self_path = str(resolution["paper_path"])
                remaining_failures = [
                    reason
                    for reason in audit.failures
                    if not str(reason).startswith(f"長文定型文の再利用を検出: {self_path} ")
                ]
                if len(remaining_failures) != len(audit.failures):
                    # Only exempt self-overlap if the resubmission genuinely expands the paper.
                    old_status = audit.status
                    audit.failures = remaining_failures
                    audit.status = (
                        "FAIL"
                        if audit.failures
                        else ("WARN" if audit.warnings else "PASS")
                    )
                    if audit.status != "FAIL":
                        improves, _ = _candidate_improves_existing_paper(
                            repo_root, repo_root / self_path, raw, audit
                        )
                        if not improves:
                            audit.status = old_status

            if audit.status == "FAIL":
                blocked_path = block_payload(source, BLOCKED_RESEARCH)
                replace_json(
                    result_path,
                    {
                        "schema_version": 1,
                        "artifact_type": "research",
                        "status": "blocked_quality",
                        "source_sha256": payload_hash,
                        "normalized_source_sha256": (
                            sha256_bytes(raw.encode("utf-8"))
                            if japanese_normalized
                            else None
                        ),
                        "japanese_normalized": japanese_normalized,
                        "blocked_path": repo_relative(blocked_path, repo_root),
                        "canonical_id": meta.get("canonical_id"),
                        "worker_completed_at": meta.get("worker_completed_at"),
                        "worker_run_key": meta.get("worker_run_key"),
                        "quality_metrics": research_quality_metrics(audit),
                        "failures": audit.failures,
                        "processed_at": now(),
                    },
                )
                terminal += 1
                continue

            if resolution["status"] == "retired":
                source.unlink()
                replace_json(
                    result_path,
                    {
                        "schema_version": 1,
                        "artifact_type": "research",
                        "status": "already_represented",
                        "identity_disposition": "retired",
                        "retirement_id": resolution["retirement_id"],
                        "source_sha256": payload_hash,
                        "canonical_id": resolution["canonical_id"],
                        "worker_completed_at": meta.get("worker_completed_at"),
                        "worker_run_key": meta.get("worker_run_key"),
                        "quality_metrics": research_quality_metrics(audit),
                        "processed_at": now(),
                    },
                )
                terminal += 1
                continue
            if resolution["status"] == "represented":
                if reaud_target:
                    version = str(meta.get("under16kb_reaudit_version") or "").strip()
                    if version != under16_reaudit.REAUDIT_VERSION:
                        raise ValueError(
                            "under16kb re-audit version mismatch: "
                            f"{version!r} != {under16_reaudit.REAUDIT_VERSION!r}"
                        )
                    if meta.get("under16kb_reaudit_passed") is not True:
                        raise ValueError("under16kb_reaudit_passed must be true")

                    target_rel = Path(reaud_target).as_posix()
                    target_parts = Path(target_rel).parts
                    if (
                        not target_rel.startswith("papers/")
                        or ".." in target_parts
                        or Path(target_rel).is_absolute()
                    ):
                        raise ValueError(f"unsafe under16kb re-audit target: {target_rel}")
                    represented_path = str(resolution.get("paper_path") or "")
                    if represented_path != target_rel:
                        raise ValueError(
                            "under16kb re-audit target does not match represented paper: "
                            f"{target_rel} != {represented_path}"
                        )

                    target = repo_root / target_rel
                    if not target.is_file():
                        raise ValueError(
                            f"under16kb re-audit target is missing: {target_rel}"
                        )
                    current_bytes = target.read_bytes()
                    current_hash = sha256_bytes(current_bytes)
                    current_blob_sha = under16_reaudit.git_blob_sha(current_bytes)
                    expected_hash = str(
                        meta.get("under16kb_reaudit_source_sha256") or ""
                    ).strip()
                    expected_blob_sha = str(
                        meta.get("under16kb_reaudit_source_git_blob_sha") or ""
                    ).strip()
                    hash_mismatch = bool(expected_hash and expected_hash != current_hash)
                    blob_matches, legacy_blob_used = verify_reaudit_blob_sha(
                        current_bytes, expected_blob_sha
                    )
                    blob_mismatch = bool(expected_blob_sha and not blob_matches)
                    missing_hashes = not expected_hash and not expected_blob_sha
                    hash_mismatch_overridden = False
                    content_comparison: dict[str, Any] | None = None
                    if missing_hashes or hash_mismatch or blob_mismatch:
                        improves, content_comparison = _candidate_improves_existing_paper(
                            repo_root, target, raw, audit
                        )
                        if not improves:
                            if missing_hashes:
                                raise ValueError(
                                    "under16kb re-audit requires source SHA-256 or git blob SHA"
                                )
                            if hash_mismatch:
                                raise RuntimeError(
                                    "under16kb re-audit source changed since review (SHA-256): "
                                    f"{expected_hash} != {current_hash}"
                                )
                            raise RuntimeError(
                                "under16kb re-audit source changed since review (git blob SHA): "
                                f"{expected_blob_sha} != {current_blob_sha}"
                            )
                        hash_mismatch_overridden = True

                    target.write_text(raw, encoding="utf-8")
                    if paper_index is not None:
                        research_job_reconciliation.register_paper_in_index(
                            paper_index, target, repo_root
                        )
                    source.unlink()
                    replace_json(
                        result_path,
                        {
                            "schema_version": 1,
                            "artifact_type": "research",
                            "status": "imported",
                            "source_sha256": payload_hash,
                            "canonical_id": meta.get("canonical_id"),
                            "paper_path": target_rel,
                            "reaudit_update": True,
                            "reaudit_version": version,
                            "legacy_escaped_git_blob_sha_accepted": legacy_blob_used,
                            "hash_mismatch_overridden_by_longer_content": hash_mismatch_overridden,
                            "content_comparison": content_comparison,
                            "previous_paper_sha256": current_hash,
                            "previous_paper_git_blob_sha": current_blob_sha,
                            "audit_status": audit.status,
                            "japanese_normalized": japanese_normalized,
                            "worker_completed_at": meta.get("worker_completed_at"),
                            "worker_run_key": meta.get("worker_run_key"),
                            "quality_metrics": research_quality_metrics(audit),
                            "processed_at": now(),
                        },
                    )
                    imported += 1
                    terminal += 1
                    continue

                represented_path = str(resolution.get("paper_path") or "")
                existing_target = repo_root / represented_path if represented_path else None
                if existing_target is not None and existing_target.is_file():
                    improves, content_comparison = _candidate_improves_existing_paper(
                        repo_root, existing_target, raw, audit
                    )
                    if improves:
                        current_bytes = existing_target.read_bytes()
                        current_hash = sha256_bytes(current_bytes)
                        existing_target.write_text(raw, encoding="utf-8")
                        if paper_index is not None:
                            research_job_reconciliation.register_paper_in_index(
                                paper_index, existing_target, repo_root
                            )
                        source.unlink()
                        replace_json(
                            result_path,
                            {
                                "schema_version": 1,
                                "artifact_type": "research",
                                "status": "imported",
                                "source_sha256": payload_hash,
                                "canonical_id": meta.get("canonical_id"),
                                "paper_path": represented_path,
                                "replaced_existing": True,
                                "content_comparison": content_comparison,
                                "previous_paper_sha256": current_hash,
                                "audit_status": audit.status,
                                "japanese_normalized": japanese_normalized,
                                "worker_completed_at": meta.get("worker_completed_at"),
                                "worker_run_key": meta.get("worker_run_key"),
                                "quality_metrics": research_quality_metrics(audit),
                                "processed_at": now(),
                            },
                        )
                        imported += 1
                        terminal += 1
                        continue

                source.unlink()
                replace_json(
                    result_path,
                    {
                        "schema_version": 1,
                        "artifact_type": "research",
                        "status": "already_represented",
                        "source_sha256": payload_hash,
                        "canonical_id": meta.get("canonical_id"),
                        "paper_path": resolution.get("paper_path"),
                        "worker_completed_at": meta.get("worker_completed_at"),
                        "worker_run_key": meta.get("worker_run_key"),
                        "quality_metrics": research_quality_metrics(audit),
                        "processed_at": now(),
                    },
                )
                terminal += 1
                continue

            lineage = infer_inference_lineage(meta, repo_root)

            target_dir = repo_root / "papers" / "inference" / lineage
            target_dir.mkdir(parents=True, exist_ok=True)
            target = target_dir / paper_filename(meta)
            if target.exists():
                alternate = target.with_name(
                    f"{target.stem}-{hashlib.sha256(str(meta.get('canonical_id')).encode('utf-8')).hexdigest()[:8]}.md"
                )
                if alternate.exists():
                    raise RuntimeError(f"paper target collision: {target} / {alternate}")
                target = alternate

            target.write_text(raw, encoding="utf-8")
            if paper_index is not None:
                research_job_reconciliation.register_paper_in_index(
                    paper_index, target, repo_root
                )
            post = resolve_paper_identity.resolve(
                repo_root,
                record,
                paper_index=paper_index,
                retirement_registry=retirement_registry,
            )
            if post["status"] != "represented" or post.get("paper_path") != repo_relative(target, repo_root):
                target.unlink(missing_ok=True)
                raise RuntimeError("post-write identity resolution did not resolve to the imported paper")

            source.unlink()
            replace_json(
                result_path,
                {
                    "schema_version": 1,
                    "artifact_type": "research",
                    "status": "imported",
                    "source_sha256": payload_hash,
                    "canonical_id": meta.get("canonical_id"),
                    "paper_path": target.relative_to(repo_root).as_posix(),
                    "lineage": lineage,
                    "audit_status": audit.status,
                    "japanese_normalized": japanese_normalized,
                    "worker_completed_at": meta.get("worker_completed_at"),
                    "worker_run_key": meta.get("worker_run_key"),
                    "quality_metrics": research_quality_metrics(audit),
                    "processed_at": now(),
                },
            )
            imported += 1
            terminal += 1
        except Exception as exc:
            # An earlier branch may already have moved the source to blocked/ or
            # published a paper. Never hide that exception by trying to move a
            # now-missing source a second time (or invent a misleading receipt).
            if not source.is_file():
                raise RuntimeError(
                    f"Research import failed after source moved: {source}; "
                    f"original error: {type(exc).__name__}: {exc}"
                ) from exc
            blocked_path = block_payload(source, BLOCKED_RESEARCH)
            replace_json(
                result_path,
                {
                    "schema_version": 1,
                    "artifact_type": "research",
                    "status": "blocked_import",
                    "source_sha256": payload_hash,
                    "blocked_path": repo_relative(blocked_path, repo_root),
                    "error": f"{type(exc).__name__}: {exc}",
                    "processed_at": now(),
                },
            )
            terminal += 1

    if imported:
        if not defer_reaudit_queue_refresh:
            try:
                queue = under16_reaudit.build_queue(repo_root)
                under16_reaudit.write_queue(repo_root, queue)
            except Exception as exc:
                print(
                    "warning: under-16KB re-audit queue refresh failed after durable Research import: "
                    f"{type(exc).__name__}: {exc}",
                    file=sys.stderr,
                )

        # These are derived-view refreshes. A stale README/worklist is repairable,
        # while losing an already validated Library import is not. Keep failures
        # visible on stderr but do not roll back durable inbox progress.
        survey.ROOT = repo_root / ".survey"
        try:
            survey.render()
        except Exception as exc:
            print(f"warning: survey.render failed after durable Research import: {type(exc).__name__}: {exc}", file=sys.stderr)
        try:
            research_job_reconciliation.reconcile(repo_root)
        except Exception as exc:
            print(f"warning: research reconciliation failed after durable Research import: {type(exc).__name__}: {exc}", file=sys.stderr)

    return imported, terminal


def discovery_records(payload: dict[str, Any]) -> list[dict[str, Any]]:
    records = payload.get("records")
    if not isinstance(records, list):
        raise ValueError("Discovery artifact requires records[]")
    out: list[dict[str, Any]] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"records[{index}] must be an object")
        classification = str(record.get("classification") or "").strip()
        if classification not in CLASSIFICATIONS:
            raise ValueError(f"records[{index}].classification must be accept/unrelated/borderline")
        canonical_id = str(record.get("canonical_id") or "").strip()
        if not canonical_id:
            raise ValueError(f"records[{index}].canonical_id is required")
        reason = str(record.get("reason") or "").strip()
        if not reason:
            raise ValueError(f"records[{index}].reason is required")
        out.append(record)
    return out


def split_oversized_discovery_sources(max_records: int | None) -> int:
    """Split large immutable Discovery runs into bounded GitHub-side work chunks.

    The original run payload is retained byte-for-byte under retained/discovery-source.
    Chunk files are deterministic derived work artifacts; they preserve provenance and
    allow downstream precheck/relevance work to stay within a records-per-invocation cap.
    """
    if max_records is None or max_records <= 0:
        return 0
    WAITING_DISCOVERY.mkdir(parents=True, exist_ok=True)
    RETAINED_DISCOVERY_SOURCE.mkdir(parents=True, exist_ok=True)
    split_count = 0

    for source in sorted(WAITING_DISCOVERY.glob("*.json")):
        if "--chunk-" in source.stem:
            continue
        try:
            payload = read_json(source)
            records = discovery_records(payload)
        except Exception:
            continue
        if len(records) <= max_records:
            continue

        parent_run_key = str(payload.get("parent_run_key") or payload.get("run_key") or source.stem)
        chunk_count = (len(records) + max_records - 1) // max_records
        for index in range(chunk_count):
            lo = index * max_records
            hi = min(len(records), lo + max_records)
            chunk_payload = dict(payload)
            chunk_payload["records"] = records[lo:hi]
            chunk_payload["record_count"] = hi - lo
            chunk_payload["parent_run_key"] = parent_run_key
            chunk_payload["run_key"] = (
                f"{parent_run_key}::chunk-{index + 1:04d}-of-{chunk_count:04d}"
            )
            chunk_payload["chunk_index"] = index + 1
            chunk_payload["chunk_count"] = chunk_count
            chunk_payload["source_record_count"] = len(records)
            chunk_path = WAITING_DISCOVERY / (
                f"{source.stem}--chunk-{index + 1:04d}-of-{chunk_count:04d}.json"
            )
            write_json_if_absent(chunk_path, chunk_payload)

        retained = RETAINED_DISCOVERY_SOURCE / source.name
        if retained.exists():
            if retained.read_bytes() != source.read_bytes():
                retained = RETAINED_DISCOVERY_SOURCE / (
                    f"{source.stem}-{sha256_bytes(source.read_bytes())[:12]}{source.suffix}"
                )
        retained.parent.mkdir(parents=True, exist_ok=True)
        if retained.exists():
            if retained.read_bytes() != source.read_bytes():
                raise RuntimeError(f"retained Discovery source collision: {retained}")
            source.unlink(missing_ok=True)
        else:
            source.replace(retained)
        split_count += 1

    return split_count


def discovery_source_priority(path: Path) -> tuple[int, str]:
    """Prefer recovery work so repaired holes cannot starve behind fresh intake."""
    name = path.name
    recovery_prefixes = (
        "retry-legacy-block-",
        "retry-precheck-",
        "retry-provider-gap-",
        "retry-provider-alias-",
    )
    return (0 if name.startswith(recovery_prefixes) else 1, name)


def select_discovery_sources(max_records: int | None) -> list[Path]:
    selected: list[Path] = []
    used_records = 0
    for source in sorted(WAITING_DISCOVERY.glob("*.json"), key=discovery_source_priority):
        try:
            count = len(discovery_records(read_json(source)))
        except Exception:
            count = 0
        if max_records is not None and max_records > 0:
            if selected and used_records + count > max_records:
                break
            if not selected and count > max_records:
                # Oversized valid payloads should already have been split. Select
                # an invalid/unexpected survivor alone so it can be blocked instead
                # of permanently starving the FIFO.
                selected.append(source)
                break
        selected.append(source)
        used_records += count
        if max_records is not None and max_records > 0 and used_records >= max_records:
            break
    return selected


def preferred_candidate_id(record: dict[str, Any]) -> str | None:
    identifiers = set(paper_identity.record_identifiers(record))
    aliases = record.get("identity_tokens")
    if isinstance(aliases, list):
        for value in aliases:
            normalized = paper_identity.safe_norm_id(value)
            if normalized:
                identifiers.add(normalized)
    elif aliases:
        normalized = paper_identity.safe_norm_id(aliases)
        if normalized:
            identifiers.add(normalized)

    # Prefer stable public-paper identifiers that avoid provider-specific
    # anti-bot failures. OpenReview remains the last exact-ID route.
    for prefix in ("arXiv:", "DOI:", "SemanticScholar:", "OpenReview:"):
        matches = sorted(value for value in identifiers if value.startswith(prefix))
        if matches:
            return matches[0]
    return None


def candidate_request_id(token: str, batch_index: int) -> str:
    return f"libimp-{hashlib.sha256(token.encode('utf-8')).hexdigest()[:16]}-pre{batch_index:02d}"


def relevance_request_id(token: str, index: int, classification: str) -> str:
    suffix = "unrel" if classification == "unrelated" else "border"
    return f"libimp-{hashlib.sha256(token.encode('utf-8')).hexdigest()[:16]}-{suffix}-{index:03d}"


def merge_library_reason(provider_record: dict[str, Any], library_records: list[dict[str, Any]]) -> dict[str, Any]:
    candidate = dict(provider_record)
    candidate_tokens = paper_identity.identity_tokens(candidate)
    candidate_stable_tokens = paper_identity.stable_identity_tokens(candidate)
    for record in library_records:
        record_stable_tokens = paper_identity.stable_identity_tokens(record)
        # A title overlap must not bridge records whose stable identifiers conflict.
        # When either side lacks stable identifiers, retain the existing title fallback.
        if (candidate_stable_tokens and record_stable_tokens
                and not candidate_stable_tokens & record_stable_tokens):
            continue
        if candidate_tokens & paper_identity.identity_tokens(record):
            candidate["reason"] = record.get("reason")
            if record.get("lineage"):
                candidate["lineage"] = record.get("lineage")
            proposal = record.get("lineage_proposal")
            if isinstance(proposal, dict):
                candidate["lineage_proposal"] = proposal
            candidate["library_body_check"] = record.get("body_check")
            candidate["library_source_run_file"] = record.get("source_run_file")
            if record.get("origin"):
                candidate["origin"] = record.get("origin")
            if record.get("borderline_recheck_count_before") is not None:
                candidate["borderline_recheck_count_before"] = record.get("borderline_recheck_count_before")
            break
    return candidate


def create_relevance_requests(repo_root: Path, token: str, records: list[dict[str, Any]]) -> tuple[list[str], list[str]]:
    waiting: list[str] = []
    failures: list[str] = []
    for index, record in enumerate(records, 1):
        classification = str(record["classification"])
        request_id = relevance_request_id(token, index, classification)
        request_path = repo_root / RELEVANCE_REQUESTS / f"{request_id}.json"
        result_path = repo_root / RELEVANCE_RESULTS / f"{request_id}.json"
        request = {
            "schema_version": 1,
            "request_id": request_id,
            "operation": "mark_unrelated" if classification == "unrelated" else "mark_borderline",
            "canonical_id": record["canonical_id"],
            "reason": record["reason"],
            "title": record.get("title"),
            "identity_tokens": list(record.get("identity_tokens") or []),
            "linked_from": [
                item
                for item in list(record.get("linked_from") or [])
                if isinstance(item, str) and item.strip()
            ],
            "worker_id": "library-import-inbox",
            "run_key": f"library-import-{hashlib.sha256(token.encode('utf-8')).hexdigest()[:12]}",
            "source_precheck_request_id": record.get("source_precheck_request_id"),
            "reconsidered_from_borderline": record.get("origin") == "borderline_reconsideration",
        }
        write_json_if_absent(request_path, request)
        if not result_path.exists():
            waiting.append(request_id)
            continue
        result = read_json(result_path)
        if result.get("ok") is not True:
            failures.append(request_id)
    return waiting, failures


def create_accept_pipeline(
    repo_root: Path,
    token: str,
    records: list[dict[str, Any]],
) -> tuple[list[str], list[str], list[str], list[str], dict[str, int]]:
    id_to_records: dict[str, list[dict[str, Any]]] = {}
    missing_ids: list[str] = []
    for record in records:
        identifier = preferred_candidate_id(record)
        if identifier is None:
            missing_ids.append(str(record.get("canonical_id")))
            continue
        id_to_records.setdefault(identifier, []).append(record)

    identifiers = sorted(id_to_records)
    batches = [identifiers[i : i + 100] for i in range(0, len(identifiers), 100)]
    waiting: list[str] = []
    failures: list[str] = []
    candidate_gaps: list[str] = []
    submission_waiting: list[str] = []
    counts = {"allowed": 0, "filtered": 0, "submitted": 0}

    for batch_index, batch in enumerate(batches, 1):
        reconsider_identifiers = sorted(
            ident
            for ident in batch
            if any(
                record.get("origin") == "borderline_reconsideration"
                for record in id_to_records.get(ident, [])
            )
        )
        request_id = candidate_request_id(token, batch_index)
        request_path = repo_root / PRECHECK_REQUESTS / f"{request_id}.json"
        result_path = repo_root / PRECHECK_RESULTS / f"{request_id}.json"
        request = {
            "schema_version": 3,
            "operation": "precheck_discovery_candidates",
            "request_id": request_id,
            "collector_id": "library-candidate-intake",
            "run_key": f"library-import-{hashlib.sha256(token.encode('utf-8')).hexdigest()[:12]}",
            "axis": "library-candidate-intake",
            "target_unseen": len(batch),
            "provider": "candidate_id_lookup",
            "source_url": "identifier://approved-public-apis",
            "identifiers": batch,
            "reconsider_identifiers": reconsider_identifiers,
        }
        write_json_if_absent(request_path, request)

        if not result_path.exists():
            waiting.append(request_id)
            continue
        result = read_json(result_path)
        if result.get("ok") is not True or result.get("evaluation_allowed") is not True:
            failures.append(request_id)
            continue

        statuses = result.get("candidate_statuses")
        if isinstance(statuses, list):
            counts["filtered"] += sum(
                1
                for row in statuses
                if isinstance(row, dict) and row.get("status") == "filtered_by_snapshot"
            )
            unresolved = [
                row
                for row in statuses
                if isinstance(row, dict)
                and row.get("status") in {"provider_unresolved", "provider_error"}
            ]
            candidate_gaps.extend(
                str(row.get("requested_id") or request_id) for row in unresolved
            )

        allowed_rows = result.get("allowed_records")
        if not isinstance(allowed_rows, list):
            failures.append(request_id + ":missing_allowed_records")
            continue
        allowed_candidates: list[dict[str, Any]] = []
        library_batch_records = [
            record for ident in batch for record in id_to_records.get(ident, [])
        ]
        for row in allowed_rows:
            if not isinstance(row, dict) or not isinstance(row.get("record"), dict):
                continue
            allowed_candidates.append(merge_library_reason(row["record"], library_batch_records))
        counts["allowed"] += len(allowed_candidates)

        submission_count = max((len(allowed_candidates) + 4) // 5, 0)
        for submission_index in range(submission_count):
            candidates = allowed_candidates[submission_index * 5 : (submission_index + 1) * 5]
            submission_id = f"{request_id}-sub{submission_index + 1:02d}"
            submission_path = repo_root / DISCOVERY_SUBMISSIONS / f"{submission_id}.json"
            queue_result_path = repo_root / DISCOVERY_RESULTS / f"{submission_id}.json"
            submission = {
                "schema_version": 1,
                "operation": "submit_discovery_round",
                "candidates": candidates,
                "discovery_stats": {
                    "run_key": request["run_key"],
                    "round": request_id,
                    "axis": request["axis"],
                    "trigger": "explicit_user_request",
                    "candidate_count": len(allowed_candidates),
                    "round_submission_count": submission_count,
                    "round_submission_index": submission_index + 1,
                    "query_summary": "ChatGPT Libraryで本文確認・分類済みのaccept候補をID照合して取り込む。",
                },
                "discovery_precheck": {
                    "request_id": request_id,
                    "result_path": PRECHECK_RESULTS.joinpath(f"{request_id}.json").as_posix(),
                    "receipt": result.get("receipt"),
                },
                "user_directed_request": {
                    "request_id": f"library-import-{hashlib.sha256(token.encode('utf-8')).hexdigest()[:12]}",
                    "summary": "ChatGPT Libraryに保存済みのDiscovery判定をGitHub正規候補へ取り込む。",
                },
            }
            write_json_if_absent(submission_path, submission)
            counts["submitted"] += len(candidates)
            if not queue_result_path.exists():
                submission_waiting.append(submission_id)
                continue
            queue_result = read_json(queue_result_path)
            if queue_result.get("ok") is not True:
                failures.append(submission_id)
                continue
            for candidate in candidates:
                if candidate.get("origin") != "borderline_reconsideration":
                    continue
                reference_relevance_ledger.clear_borderline(
                    repo_root / reference_relevance_ledger.DEFAULT_BORDERLINE_LEDGER,
                    canonical_id=str(candidate.get("canonical_id") or ""),
                    identity_tokens=list(candidate.get("identity_tokens") or []),
                )

    candidate_gaps.extend(missing_ids)
    return waiting, submission_waiting, failures, sorted(set(candidate_gaps)), counts


def retain_provider_gap_payload(
    repo_root: Path,
    source: Path,
    payload: dict[str, Any],
    failed_ids: list[str],
) -> str | None:
    """Retain only unresolved accept candidates without blocking successful peers."""
    failed = {str(item).strip() for item in failed_ids if str(item).strip()}
    if not failed:
        return None

    gap_records: list[dict[str, Any]] = []
    for record in discovery_records(payload):
        if record.get("classification") != "accept":
            continue
        identity = preferred_candidate_id(record) or str(record.get("canonical_id") or "").strip()
        if identity in failed:
            gap_records.append(record)
    if not gap_records:
        return None

    parent_run_key = str(payload.get("parent_run_key") or payload.get("run_key") or source.stem)
    gap_payload = dict(payload)
    gap_payload["records"] = gap_records
    gap_payload["record_count"] = len(gap_records)
    gap_payload["parent_run_key"] = parent_run_key
    gap_payload["run_key"] = f"{parent_run_key}::provider-gap"
    gap_payload["provider_gap_from"] = repo_relative(source, repo_root)
    gap_payload["provider_gap_ids"] = sorted(failed)

    target = repo_root / BLOCKED_DISCOVERY_PROVIDER / f"{source.stem}--provider-gap.json"
    write_json_if_absent(target, gap_payload)
    return repo_relative(target, repo_root)


def terminalize_discovery(
    repo_root: Path,
    source: Path,
    token: str,
    payload_hash: str,
    status: str,
    detail: dict[str, Any],
    *,
    blocked: bool,
) -> None:
    result_path = repo_root / RESULT_DISCOVERY / result_filename(source)
    source_ref: str | None = None
    if blocked:
        blocked_path = block_payload(source, repo_root / BLOCKED_DISCOVERY)
        source_ref = repo_relative(blocked_path, repo_root)
    else:
        source.unlink(missing_ok=True)
    replace_json(
        result_path,
        {
            "schema_version": 1,
            "artifact_type": "discovery",
            "status": status,
            "source_sha256": payload_hash,
            "retained_payload": source_ref,
            "processed_at": now(),
            **detail,
        },
    )


def process_discovery(
    repo_root: Path,
    max_records: int | None = None,
) -> tuple[int, int]:
    recover_retryable_precheck_provenance_blocks(repo_root)
    recover_candidate_provider_gap_blocks(repo_root)
    recover_provider_gap_alias_blocks(repo_root)
    PENDING_DISCOVERY.mkdir(parents=True, exist_ok=True)
    WAITING_DISCOVERY.mkdir(parents=True, exist_ok=True)
    advanced = 0
    terminal = 0

    for source in sorted(PENDING_DISCOVERY.glob("*.json")):
        target = WAITING_DISCOVERY / source.name
        if target.exists():
            if target.read_bytes() != source.read_bytes():
                target = WAITING_DISCOVERY / f"{source.stem}-{sha256_bytes(source.read_bytes())[:12]}.json"
            else:
                source.unlink()
                continue
        source.replace(target)
        advanced += 1

    split_oversized_discovery_sources(DISCOVERY_CHUNK_RECORDS)
    waiting_sources = select_discovery_sources(max_records)
    for source in waiting_sources:
        token = source_token(source)
        raw_bytes = source.read_bytes()
        payload_hash = sha256_bytes(raw_bytes)
        try:
            payload = read_json(source)
            records = discovery_records(payload)
        except Exception as exc:
            terminalize_discovery(
                repo_root,
                source,
                token,
                payload_hash,
                "blocked_invalid",
                {"error": f"{type(exc).__name__}: {exc}"},
                blocked=True,
            )
            terminal += 1
            continue

        accepts = [r for r in records if r["classification"] == "accept"]
        relevance = [r for r in records if r["classification"] in {"unrelated", "borderline"}]

        try:
            rel_waiting, rel_failures = create_relevance_requests(repo_root, token, relevance)
            pre_waiting, sub_waiting, accept_failures, candidate_gaps, counts = create_accept_pipeline(
                repo_root, token, accepts
            )
        except Exception as exc:
            terminalize_discovery(
                repo_root,
                source,
                token,
                payload_hash,
                "blocked_pipeline",
                {"error": f"{type(exc).__name__}: {exc}"},
                blocked=True,
            )
            terminal += 1
            continue

        failures = rel_failures + accept_failures
        if failures:
            terminalize_discovery(
                repo_root,
                source,
                token,
                payload_hash,
                "blocked_downstream",
                {
                    "record_count": len(records),
                    "accept_count": len(accepts),
                    "relevance_count": len(relevance),
                    "failures": sorted(set(failures)),
                    "counts": counts,
                },
                blocked=True,
            )
            terminal += 1
            continue

        if rel_waiting or pre_waiting or sub_waiting:
            advanced += 1
            continue

        provider_gap_path = retain_provider_gap_payload(
            repo_root, source, payload, candidate_gaps
        )
        terminalize_discovery(
            repo_root,
            source,
            token,
            payload_hash,
            "imported_with_provider_gaps" if provider_gap_path else "imported",
            {
                "record_count": len(records),
                "run_key": payload.get("run_key"),
                "parent_run_key": payload.get("parent_run_key"),
                "chunk_index": payload.get("chunk_index"),
                "chunk_count": payload.get("chunk_count"),
                "worker_id": payload.get("worker_id"),
                "accept_count": len(accepts),
                "relevance_count": len(relevance),
                "provider_gap_count": len(candidate_gaps),
                "provider_gap_ids": candidate_gaps,
                "provider_gap_payload": provider_gap_path,
                "counts": counts,
            },
            blocked=False,
        )
        terminal += 1

    return advanced, terminal


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--max-research", type=int, default=None)
    parser.add_argument(
        "--max-reaudit", type=int, default=None,
        help="Additional prioritized under-16KB re-audit slots, separate from --max-research",
    )
    parser.add_argument(
        "--defer-reaudit-queue-refresh", action="store_true",
        help="Rebuild the hash-pinned re-audit queue from final main after the checkpoint",
    )
    parser.add_argument("--max-discovery-records", type=int, default=None)
    parser.add_argument("--skip-discovery", action="store_true", help="Process Research only")
    parser.add_argument("--skip-research", action="store_true", help="Process Discovery only")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()

    if args.skip_research:
        research_imported, research_terminal = 0, 0
        returned_queue = {"count": None}
    else:
        research_imported, research_terminal = process_research(
            repo_root,
            args.max_research,
            max_reaudit=args.max_reaudit,
            defer_reaudit_queue_refresh=args.defer_reaudit_queue_refresh,
        )
        returned_queue = sync_returned_research_queue(repo_root)
    if args.skip_discovery:
        discovery_advanced, discovery_terminal = 0, 0
    else:
        discovery_advanced, discovery_terminal = process_discovery(
            repo_root, args.max_discovery_records
        )

    summary = {
        "ok": True,
        "processed_at": now(),
        "research_imported": research_imported,
        "research_terminal": research_terminal,
        "returned_research_count": returned_queue["count"],
        "discovery_advanced": discovery_advanced,
        "discovery_terminal": discovery_terminal,
    }
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

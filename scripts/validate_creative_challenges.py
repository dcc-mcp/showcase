"""Validate creative-challenges.json schema integrity and docs sync."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ALLOWED_DIFFICULTIES = {"beginner", "intermediate", "advanced"}
ALLOWED_WORKFLOW_TYPES = {"single-dcc", "cross-dcc"}
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TAG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DOC_INDEX_ID_RE = re.compile(r"^\|\s*`([a-z0-9]+(?:-[a-z0-9]+)*)`\s*\|", re.MULTILINE)
DOC_HEADER_ID_RE = re.compile(r"^###\s+\d+\.\s+.+\(`([a-z0-9]+(?:-[a-z0-9]+)*)`\)\s*$", re.MULTILINE)
DOC_BULLET_ID_RE = re.compile(r"^[-*]\s+`([a-z0-9]+(?:-[a-z0-9]+)*)`\s*$", re.MULTILINE)
PRIVATE_PATH_RE = re.compile(
    r"(?:\b[A-Za-z]:[\\/]|\\\\[A-Za-z0-9_.-]+[\\/]|/(?:Users|home)/[^/\s]+|file:///|"
    r"\b192\.168\.\d+\.\d+\b|\b10\.\d+\.\d+\.\d+\b|\b172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+\b)",
    re.IGNORECASE,
)

REQUIRED_TOP_FIELDS = (
    "schema_version",
    "catalog_id",
    "title",
    "description",
    "entry_contract",
    "workflow_guide",
    "challenges",
)

REQUIRED_CHALLENGE_FIELDS = (
    "id",
    "title",
    "difficulty",
    "category",
    "workflow_type",
    "target_dccs",
    "prompt",
    "deliverables",
    "quality_checklist",
    "tags",
)


def _is_nonempty_str(value):
    return isinstance(value, str) and bool(value.strip())


def _resolve_repo_file(raw, root_path):
    """Resolve a repo-relative file without traversal, drive, or symlink escapes."""
    if not _is_nonempty_str(raw) or any(ord(c) < 32 for c in raw):
        return None
    try:
        parsed = urlsplit(raw)
    except ValueError:
        return None
    if parsed.scheme or parsed.netloc or parsed.query or parsed.fragment:
        return None
    path = parsed.path
    for _ in range(4):
        decoded = unquote(path)
        if decoded == path:
            break
        path = decoded
    if (
        not path
        or "%" in path
        or "\\" in path
        or ":" in path
        or path.startswith("/")
        or any(not part or part.startswith(".") for part in path.split("/"))
    ):
        return None
    target = (root_path / path).resolve()
    if not target.is_relative_to(root_path.resolve()) or not target.is_file():
        return None
    return target


def _check_string_list(items, field_name, prefix, errors, *, pattern=None):
    if not isinstance(items, list) or not items:
        errors.append(f"{prefix}.{field_name}: must be a non-empty list of strings")
        return
    seen = set()
    for idx, item in enumerate(items):
        if not _is_nonempty_str(item):
            errors.append(f"{prefix}.{field_name}[{idx}]: must be a non-empty string")
            continue
        if PRIVATE_PATH_RE.search(item):
            errors.append(f"{prefix}.{field_name}[{idx}]: contains private path or LAN IP")
        if pattern and not pattern.fullmatch(item):
            errors.append(f"{prefix}.{field_name}[{idx}]: invalid format {item!r}")
        if item in seen:
            errors.append(f"{prefix}.{field_name}[{idx}]: duplicate value {item!r}")
        seen.add(item)


def validate_catalog(data, root=None):
    errors = []
    if not isinstance(data, dict):
        return ["catalog root must be a JSON object"]

    for field in REQUIRED_TOP_FIELDS:
        if field not in data:
            errors.append(f"missing required top-level field {field!r}")

    for field in ("schema_version", "catalog_id", "title", "description", "entry_contract", "workflow_guide"):
        if field in data:
            val = data[field]
            if not _is_nonempty_str(val):
                errors.append(f"{field}: must be a non-empty string")
            elif PRIVATE_PATH_RE.search(val):
                errors.append(f"{field}: contains private path or LAN IP")

    if root is not None:
        root_path = Path(root)
        for ref_field in ("entry_contract", "workflow_guide"):
            rel = data.get(ref_field)
            if _is_nonempty_str(rel) and _resolve_repo_file(rel, root_path) is None:
                errors.append(f"{ref_field}: referenced file {rel!r} is missing or escapes repository root")

    challenges = data.get("challenges")
    if not isinstance(challenges, list) or not challenges:
        errors.append("challenges: must be a non-empty list")
        return errors

    seen_ids = set()
    for index, challenge in enumerate(challenges):
        prefix = f"challenges[{index}]"
        if not isinstance(challenge, dict):
            errors.append(f"{prefix}: must be a JSON object")
            continue

        for field in REQUIRED_CHALLENGE_FIELDS:
            if field not in challenge:
                errors.append(f"{prefix}: missing required field {field!r}")

        cid = challenge.get("id")
        if not _is_nonempty_str(cid) or not ID_RE.fullmatch(cid):
            errors.append(f"{prefix}.id: must be a non-empty kebab-case slug")
        else:
            if cid in seen_ids:
                errors.append(f"{prefix}.id: duplicate challenge id {cid!r}")
            seen_ids.add(cid)
            prefix = f"challenges[{cid}]"

        for text_field in ("title", "category", "prompt"):
            val = challenge.get(text_field)
            if not _is_nonempty_str(val):
                errors.append(f"{prefix}.{text_field}: must be a non-empty string")
            elif PRIVATE_PATH_RE.search(val):
                errors.append(f"{prefix}.{text_field}: contains private path or LAN IP")

        if _is_nonempty_str(challenge.get("prompt")) and len(challenge["prompt"].strip()) < 60:
            errors.append(f"{prefix}.prompt: must be a concrete brief (>= 60 characters)")

        difficulty = challenge.get("difficulty")
        if not isinstance(difficulty, str) or difficulty not in ALLOWED_DIFFICULTIES:
            errors.append(
                f"{prefix}.difficulty: must be one of {sorted(ALLOWED_DIFFICULTIES)}, got {difficulty!r}"
            )

        workflow_type = challenge.get("workflow_type")
        if not isinstance(workflow_type, str) or workflow_type not in ALLOWED_WORKFLOW_TYPES:
            errors.append(
                f"{prefix}.workflow_type: must be one of {sorted(ALLOWED_WORKFLOW_TYPES)}, got {workflow_type!r}"
            )

        _check_string_list(challenge.get("target_dccs"), "target_dccs", prefix, errors)
        _check_string_list(challenge.get("deliverables"), "deliverables", prefix, errors)
        _check_string_list(challenge.get("quality_checklist"), "quality_checklist", prefix, errors)
        _check_string_list(challenge.get("tags"), "tags", prefix, errors, pattern=TAG_RE)

        if (
            workflow_type == "cross-dcc"
            and isinstance(challenge.get("target_dccs"), list)
            and len(challenge["target_dccs"]) < 2
        ):
            errors.append(f"{prefix}.target_dccs: cross-dcc workflow requires at least 2 target_dccs")
        elif (
            workflow_type == "single-dcc"
            and isinstance(challenge.get("target_dccs"), list)
            and len(challenge["target_dccs"]) != 1
        ):
            errors.append(f"{prefix}.target_dccs: single-dcc workflow requires exactly 1 target_dcc")

    if root is not None:
        docs_path = Path(root) / "docs" / "creative-challenges.md"
        if not docs_path.is_file():
            errors.append("docs/creative-challenges.md: file is missing")
        else:
            docs_text = docs_path.read_text(encoding="utf-8")
            index_ids = set(DOC_INDEX_ID_RE.findall(docs_text))
            for cid in sorted(seen_ids):
                if f"`{cid}`" not in docs_text:
                    errors.append(f"docs/creative-challenges.md: missing challenge id `{cid}`")
                elif cid not in index_ids:
                    errors.append(f"docs/creative-challenges.md: missing quick index row for `{cid}`")
            doc_ids = (
                index_ids
                | set(DOC_HEADER_ID_RE.findall(docs_text))
                | set(DOC_BULLET_ID_RE.findall(docs_text))
            )
            for doc_id in sorted(doc_ids - seen_ids):
                errors.append(f"docs/creative-challenges.md: stale or unknown challenge id `{doc_id}`")

    return errors


def validate_file(catalog_path, root=None):
    path = Path(catalog_path)
    if not path.is_file():
        return [f"{path}: file does not exist"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{path}: invalid JSON ({exc})"]
    return validate_catalog(data, root=root)


def main(argv=None):
    repo_root = Path(__file__).resolve().parents[1]
    catalog_path = Path(argv[1]) if argv and len(argv) > 1 else repo_root / "creative-challenges.json"
    errors = validate_file(catalog_path, root=repo_root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    print(f"Creative challenges valid: {len(data['challenges'])} challenges verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

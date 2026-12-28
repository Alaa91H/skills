#!/usr/bin/env python3
"""Synchronise and validate the curated skills collection.

Commands:
    sync   Fetch upstream repositories and refresh skills/, catalog.json,
           README.md, audit.json and site/index.html.
    check  Validate the manifest, vendored files, generated files and README offline.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

import yaml

SCHEMA_VERSION = 2
AUDIT_SCHEMA_VERSION = 1
MANIFEST_FILE = "sources.json"
CATALOG_FILE = "catalog.json"
AUDIT_FILE = "audit.json"
SITE_DIR = "site"
SITE_FILE = "site/index.html"
SITE_REPO_URL = "https://github.com/Alaa91H/skills"
README_FILE = "README.md"
NOTICES_FILE = "THIRD_PARTY_NOTICES.md"
SKILLS_DIRNAME = "skills"
SKILL_FILENAME = "SKILL.md"
CATALOG_START = "<!-- catalog:start -->"
CATALOG_END = "<!-- catalog:end -->"

COVERAGE_MIN_SOURCES = 2
COVERAGE_MIN_SKILLS = 20
NOASSERTION_LICENSE = "NOASSERTION"
NOASSERTION_NOTICE_MARKERS = ("no license", "copyright", "request")

ALLOWED_MOUNT_MODES = {"children", "tree", "file"}
ALLOWED_MANIFEST_KEYS = {"schema_version", "sources"}
REQUIRED_SOURCE_KEYS = {
    "id",
    "name",
    "repo",
    "ref",
    "category",
    "license",
    "summary",
    "tags",
    "mounts",
}
OPTIONAL_SOURCE_FLAGS = ("preferred", "allow_mismatched_names", "allow_nested_skills")
ALLOWED_SOURCE_KEYS = REQUIRED_SOURCE_KEYS | set(OPTIONAL_SOURCE_FLAGS)
ALLOWED_MOUNT_KEYS = {"src", "dest", "mode", "exclude"}

SOURCE_ENTRY_KEYS = (
    "id",
    "name",
    "repo",
    "url",
    "ref",
    "category",
    "license",
    "summary",
    "tags",
    "preferred",
    "path",
    "commit",
    "synced_at",
    "skill_count",
    "file_count",
    "bytes",
    "digest",
)
SKILL_ENTRY_KEYS = (
    "id",
    "name",
    "source",
    "path",
    "description",
    "tags",
    "preferred",
    "duplicate_of",
    "file_count",
    "bytes",
    "digest",
)

REQUIRED_DOCS = (
    "docs/ARCHITECTURE.md",
    "docs/DECISIONS.md",
    "docs/PROJECT_STATUS.md",
    "docs/ROADMAP.md",
)
OPTIONAL_DOCS = {"SESSION_LOG.md"}
REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "THIRD_PARTY_NOTICES.md",
    "sources.json",
    "catalog.json",
    "audit.json",
    SITE_FILE,
    ".github/workflows/ci.yml",
    "scripts/release.py",
    "scripts/skills_sync.py",
    *REQUIRED_DOCS,
)

ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REPO_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
REF_PATTERN = re.compile(r"^[A-Za-z0-9._/-]+$")
COMMIT_PATTERN = re.compile(r"^[0-9a-f]{40}$")
TIMESTAMP_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
SPDX_PATTERN = re.compile(r"^[A-Za-z0-9.+-]+$")
LICENSE_FILE_PATTERN = re.compile(r"^(?:LICENSE|COPYING)(?:[._-].*)?$", re.IGNORECASE)

MAX_ID_CHARS = 64
MAX_SOURCE_NAME_CHARS = 80
MAX_SUMMARY_CHARS = 300
MAX_SKILL_NAME_CHARS = 64
MAX_TAGS = 12
MAX_TAG_CHARS = 32
DESCRIPTION_ADVISORY_LIMIT = 1024
DESCRIPTION_HARD_LIMIT = 2000
AUDIT_EXCERPT_CHARS = 160

SCRIPT_EXTENSIONS = frozenset(
    {
        ".py",
        ".js",
        ".mjs",
        ".cjs",
        ".jsx",
        ".ts",
        ".tsx",
        ".sh",
        ".bash",
        ".zsh",
        ".fish",
        ".ps1",
        ".psm1",
        ".bat",
        ".cmd",
        ".rb",
        ".pl",
        ".php",
        ".lua",
        ".r",
    }
)
AUDIT_SEVERITIES = ("high", "medium", "low")
SCRIPT_RULES = (
    (
        "base64-pipe-shell",
        "high",
        re.compile(r"(?i)\bbase64\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da|k|fi)?sh\b"),
    ),
    (
        "chmod-777",
        "medium",
        re.compile(r"\bchmod\s+(?:-[A-Za-z]+\s+)*0?777\b"),
    ),
    (
        "download-pipe-shell",
        "high",
        re.compile(r"(?i)\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da|k|fi)?sh\b"),
    ),
    (
        "eval-call",
        "medium",
        re.compile(r"(?<![\w.-])eval\s*\(|(?<![\w.-])eval\s+[\"'$`]"),
    ),
    (
        "os-system",
        "high",
        re.compile(r"\bos\.system\s*\("),
    ),
    (
        "powershell-iex",
        "high",
        re.compile(r"(?i)\b(?:iex|invoke-expression)\b"),
    ),
    (
        "rm-rf-root",
        "high",
        re.compile(
            r"(?i)\brm\s+-(?:[a-z]*r[a-z]*f|[a-z]*f[a-z]*r)[a-z]*\s+"
            r"(?:--no-preserve-root\s+)?/(?=\s|$|\*|[\"'`;|&)])"
        ),
    ),
    (
        "shell-true",
        "high",
        re.compile(r"(?i)\bshell\s*=\s*true\b"),
    ),
)

SKIP_COPY_DIRS = {".git", ".hg", ".svn", "__pycache__"}
SKIP_COPY_SUFFIXES = {".pyc", ".pyo"}
DISALLOWED_PATH_PARTS = {
    ".git",
    ".hg",
    ".svn",
    ".claude",
    ".codex",
    ".agents",
    ".opencode",
    ".gemini",
    ".cursor",
    ".devin",
    ".windsurf",
    "__pycache__",
}
DISALLOWED_FILE_NAMES = {
    "AGENTS.md",
    "CLAUDE.md",
    "CLAUDE.local.md",
    "GEMINI.md",
    ".cursorrules",
    ".clinerules",
}
DISALLOWED_SYSTEM_FILES = {".DS_Store", "Thumbs.db"}

GIT_TIMEOUT_SECONDS = 600
CloneUrlFn = Callable[[str], str]


class SyncError(RuntimeError):
    """Raised when a sync cannot complete safely."""


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def utc_now() -> str:
    """Return the current UTC time as an ISO 8601 timestamp with second precision."""
    return dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def normalize_bytes(data: bytes) -> bytes:
    """Convert CRLF line endings to LF for text files; leave binary files untouched."""
    if b"\x00" in data[:8192]:
        return data
    return data.replace(b"\r\n", b"\n")


def short_commit(commit: str) -> str:
    return commit[:7]


def human_size(size: int) -> str:
    if size >= 1024 * 1024:
        return f"{size / (1024 * 1024):.1f} MB"
    if size >= 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size} B"


def is_safe_rel_path(value: Any, *, allow_empty: bool = False) -> bool:
    """Return True when value is a clean relative POSIX path without traversal segments."""
    if not isinstance(value, str):
        return False
    if value == "":
        return allow_empty
    if len(value) > 240 or "\\" in value or "\x00" in value:
        return False
    if value.startswith("/") or value.endswith("/"):
        return False
    parts = value.split("/")
    return all(part not in ("", ".", "..") for part in parts)


def is_within(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
    except ValueError:
        return False
    return True


def compute_digest(root: Path, files: list[Path]) -> tuple[str, int, int]:
    """Hash a set of files deterministically: path, length and bytes for each entry."""
    digest = hashlib.sha256()
    total_bytes = 0
    for path in sorted(files, key=lambda item: item.relative_to(root).as_posix()):
        data = path.read_bytes()
        rel = path.relative_to(root).as_posix().encode("utf-8")
        digest.update(rel)
        digest.update(b"\0")
        digest.update(str(len(data)).encode("ascii"))
        digest.update(b"\0")
        digest.update(data)
        digest.update(b"\0")
        total_bytes += len(data)
    return f"sha256:{digest.hexdigest()}", len(files), total_bytes


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    try:
        tmp_path.write_bytes(data)
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def atomic_write_text(path: Path, text: str) -> None:
    atomic_write_bytes(path, text.encode("utf-8"))


def restore_bytes(path: Path, data: bytes | None) -> None:
    if data is None:
        if path.exists():
            path.unlink()
    else:
        atomic_write_bytes(path, data)


def remove_path(path: Path) -> None:
    if path.is_dir() and not path.is_symlink():
        shutil.rmtree(path)
    elif path.exists() or path.is_symlink():
        path.unlink()


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------


def validate_manifest(manifest: Any) -> list[str]:
    """Validate the structure of sources.json and return a list of errors."""
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["sources.json: root must be a JSON object"]
    extra = sorted(set(manifest) - ALLOWED_MANIFEST_KEYS)
    if extra:
        errors.append(f"sources.json: unexpected top-level keys: {', '.join(extra)}")
    if manifest.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"sources.json: schema_version must be {SCHEMA_VERSION}")
    sources = manifest.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("sources.json: 'sources' must be a non-empty list")
        return errors

    seen_ids: set[str] = set()
    for index, source in enumerate(sources):
        prefix = f"sources.json: sources[{index}]"
        if not isinstance(source, dict):
            errors.append(f"{prefix} must be an object")
            continue
        extra_keys = sorted(set(source) - ALLOWED_SOURCE_KEYS)
        if extra_keys:
            errors.append(f"{prefix}: unexpected keys: {', '.join(extra_keys)}")
        missing_keys = sorted(REQUIRED_SOURCE_KEYS - set(source))
        if missing_keys:
            errors.append(f"{prefix}: missing keys: {', '.join(missing_keys)}")
            continue

        source_id = source["id"]
        if not isinstance(source_id, str) or not ID_PATTERN.fullmatch(source_id):
            errors.append(f"{prefix}: id must match {ID_PATTERN.pattern}")
        elif len(source_id) > MAX_ID_CHARS:
            errors.append(f"{prefix}: id is longer than {MAX_ID_CHARS} characters")
        elif source_id in seen_ids:
            errors.append(f"{prefix}: duplicate source id '{source_id}'")
        else:
            seen_ids.add(source_id)
            prefix = f"sources.json: '{source_id}'"

        name = source["name"]
        if not isinstance(name, str) or not name.strip() or len(name) > MAX_SOURCE_NAME_CHARS:
            errors.append(
                f"{prefix}: name must be a non-empty string up to {MAX_SOURCE_NAME_CHARS} chars"
            )
        if not isinstance(source["repo"], str) or not REPO_PATTERN.fullmatch(source["repo"]):
            errors.append(f"{prefix}: repo must look like 'owner/name'")
        ref = source["ref"]
        if (
            not isinstance(ref, str)
            or not REF_PATTERN.fullmatch(ref)
            or ref.startswith(("-", "/"))
            or ".." in ref
            or ref.endswith((".lock", "/"))
        ):
            errors.append(f"{prefix}: ref must be a plain branch name")
        if not isinstance(source["category"], str) or not source["category"].strip():
            errors.append(f"{prefix}: category must be a non-empty string")
        if not isinstance(source["license"], str) or not SPDX_PATTERN.fullmatch(source["license"]):
            errors.append(f"{prefix}: license must be an SPDX identifier such as MIT or Apache-2.0")
        summary = source["summary"]
        if (
            not isinstance(summary, str)
            or not summary.strip()
            or len(summary) > MAX_SUMMARY_CHARS
            or "\n" in summary
        ):
            errors.append(f"{prefix}: summary must be one line up to {MAX_SUMMARY_CHARS} chars")
        errors.extend(_validate_tags(source["tags"], prefix))
        for flag in OPTIONAL_SOURCE_FLAGS:
            if flag in source and not isinstance(source[flag], bool):
                errors.append(f"{prefix}: {flag} must be true or false")
        errors.extend(_validate_mounts(source, prefix))

    return errors


def _validate_tags(tags: Any, prefix: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(tags, list) or not tags:
        return [f"{prefix}: tags must be a non-empty list"]
    if len(tags) > MAX_TAGS:
        errors.append(f"{prefix}: tags must contain at most {MAX_TAGS} entries")
    seen: set[str] = set()
    for index, tag in enumerate(tags):
        if not isinstance(tag, str):
            errors.append(f"{prefix}: tags[{index}] must be a string")
            continue
        if not ID_PATTERN.fullmatch(tag):
            errors.append(f"{prefix}: tags[{index}] must match {ID_PATTERN.pattern}")
        elif len(tag) > MAX_TAG_CHARS:
            errors.append(f"{prefix}: tags[{index}] is longer than {MAX_TAG_CHARS} characters")
        elif tag in seen:
            errors.append(f"{prefix}: duplicate tag '{tag}'")
        else:
            seen.add(tag)
    return errors


def _validate_mounts(source: dict[str, Any], prefix: str) -> list[str]:
    errors: list[str] = []
    mounts = source.get("mounts")
    if not isinstance(mounts, list) or not mounts:
        return [f"{prefix}: mounts must be a non-empty list"]
    fixed_dests: list[str] = []
    for index, mount in enumerate(mounts):
        mprefix = f"{prefix}: mounts[{index}]"
        if not isinstance(mount, dict):
            errors.append(f"{mprefix} must be an object")
            continue
        extra = sorted(set(mount) - ALLOWED_MOUNT_KEYS)
        if extra:
            errors.append(f"{mprefix}: unexpected keys: {', '.join(extra)}")
        missing = sorted({"src", "dest", "mode"} - set(mount))
        if missing:
            errors.append(f"{mprefix}: missing keys: {', '.join(missing)}")
            continue
        src, dest, mode = mount["src"], mount["dest"], mount["mode"]
        if not is_safe_rel_path(src):
            errors.append(f"{mprefix}: src must be a clean relative path")
        if mode not in ALLOWED_MOUNT_MODES:
            errors.append(f"{mprefix}: mode must be one of {sorted(ALLOWED_MOUNT_MODES)}")
            continue
        if mode == "file":
            if not is_safe_rel_path(dest):
                errors.append(f"{mprefix}: file mounts need a non-empty relative dest")
        elif not is_safe_rel_path(dest, allow_empty=True):
            errors.append(f"{mprefix}: dest must be a clean relative path")
        exclude = mount.get("exclude", [])
        if "exclude" in mount:
            if mode == "file":
                errors.append(f"{mprefix}: exclude is not supported for file mounts")
            elif not isinstance(exclude, list) or not all(
                is_safe_rel_path(item) for item in exclude
            ):
                errors.append(f"{mprefix}: exclude must be a list of clean relative paths")
        if (
            mode != "children"
            and isinstance(dest, str)
            and is_safe_rel_path(dest, allow_empty=True)
        ):
            if dest in fixed_dests:
                errors.append(f"{mprefix}: duplicate dest '{dest}'")
            fixed_dests.append(dest)
    for index, dest in enumerate(fixed_dests):
        for other in fixed_dests[index + 1 :]:
            if other.startswith(dest + "/") or dest.startswith(other + "/"):
                errors.append(f"{prefix}: mount destinations overlap: '{dest}' and '{other}'")
    return errors


def read_manifest(repo_root: Path) -> tuple[dict[str, Any] | None, list[str]]:
    path = repo_root / MANIFEST_FILE
    if not path.is_file():
        return None, [f"{MANIFEST_FILE} is missing"]
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return None, [f"{MANIFEST_FILE}: cannot parse JSON: {exc}"]
    errors = validate_manifest(manifest)
    if errors:
        return None, errors
    return manifest, []


# ---------------------------------------------------------------------------
# Front matter and scanning
# ---------------------------------------------------------------------------


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str | None]:
    """Extract and parse YAML front matter delimited by --- lines."""
    match = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.DOTALL)
    if match is None:
        return None, "missing or unterminated YAML front matter"
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        first_line = str(exc).splitlines()[0] if str(exc) else "parse error"
        return None, f"invalid YAML front matter: {first_line}"
    if not isinstance(data, dict):
        return None, "front matter must be a YAML mapping"
    return data, None


@dataclass
class SkillScan:
    name: str
    rel_dir: str
    path: str
    description: str
    file_count: int
    bytes: int
    digest: str


@dataclass
class SourceScan:
    source_id: str
    path: str
    skills: list[SkillScan]
    file_count: int
    bytes: int
    digest: str


def _validate_skill_doc(
    skill_md: Path,
    *,
    path_label: str,
    folder_name: str,
    errors: list[str],
    warnings: list[str],
    allow_mismatched_names: bool = False,
) -> tuple[str, str]:
    """Validate SKILL.md front matter. Returns (name, normalized description)."""
    try:
        raw = skill_md.read_bytes()
    except OSError as exc:
        errors.append(f"{path_label}: cannot read {SKILL_FILENAME}: {exc}")
        return folder_name, ""
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"{path_label}: {SKILL_FILENAME} is not valid UTF-8: {exc}")
        return folder_name, ""
    if not text.strip():
        errors.append(f"{path_label}: {SKILL_FILENAME} is empty")
        return folder_name, ""

    front, error = parse_frontmatter(text)
    if error:
        errors.append(f"{path_label}: {error}")
        return folder_name, ""

    assert front is not None
    raw_name = front.get("name")
    name = folder_name
    if not isinstance(raw_name, str) or not raw_name.strip():
        errors.append(f"{path_label}: front matter is missing 'name'")
    else:
        candidate = raw_name.strip()
        if allow_mismatched_names:
            if len(candidate) > MAX_SKILL_NAME_CHARS or any(ch in candidate for ch in "\r\n\t"):
                errors.append(
                    f"{path_label}: 'name' must be a single line of at most "
                    f"{MAX_SKILL_NAME_CHARS} characters"
                )
            else:
                name = candidate
        elif not ID_PATTERN.fullmatch(candidate) or len(candidate) > MAX_SKILL_NAME_CHARS:
            errors.append(
                f"{path_label}: 'name' must be lowercase letters, digits, and hyphens "
                f"(max {MAX_SKILL_NAME_CHARS} characters)"
            )
        elif candidate != folder_name:
            errors.append(
                f"{path_label}: front matter name '{candidate}' does not match folder '{folder_name}'"
            )
        else:
            name = candidate

    raw_description = front.get("description")
    description = ""
    if not isinstance(raw_description, str) or not raw_description.strip():
        errors.append(f"{path_label}: front matter is missing 'description'")
    else:
        description = " ".join(raw_description.split())
        if len(description) > DESCRIPTION_HARD_LIMIT:
            errors.append(
                f"{path_label}: description is {len(description)} characters "
                f"(hard limit {DESCRIPTION_HARD_LIMIT})"
            )
        elif len(description) > DESCRIPTION_ADVISORY_LIMIT:
            warnings.append(
                f"{path_label}: description is {len(description)} characters "
                f"(advisory limit {DESCRIPTION_ADVISORY_LIMIT})"
            )
    return name, description


def scan_source_dir(
    source_root: Path,
    source_id: str,
    errors: list[str],
    warnings: list[str],
    *,
    allow_mismatched_names: bool = False,
    allow_nested_skills: bool = False,
) -> SourceScan:
    """Inspect one vendored source directory and return its catalog scan."""
    source_label = f"{SKILLS_DIRNAME}/{source_id}"
    all_files: list[Path] = []
    skill_dirs: list[Path] = []
    seen_skill_dirs: set[Path] = set()

    for dirpath, dirnames, filenames in os.walk(source_root, followlinks=False):
        current = Path(dirpath)
        kept_dirs: list[str] = []
        for dirname in sorted(dirnames):
            candidate = current / dirname
            rel = candidate.relative_to(source_root).as_posix()
            if candidate.is_symlink():
                errors.append(f"{source_label}/{rel}: symlinks are not allowed")
                continue
            if dirname in DISALLOWED_PATH_PARTS:
                errors.append(f"{source_label}/{rel}: disallowed directory name '{dirname}'")
                continue
            kept_dirs.append(dirname)
        dirnames[:] = kept_dirs

        for filename in sorted(filenames):
            file_path = current / filename
            rel = file_path.relative_to(source_root).as_posix()
            if file_path.is_symlink():
                errors.append(f"{source_label}/{rel}: symlinks are not allowed")
                continue
            if filename in DISALLOWED_FILE_NAMES:
                errors.append(f"{source_label}/{rel}: disallowed file name '{filename}'")
            elif filename in DISALLOWED_SYSTEM_FILES:
                errors.append(f"{source_label}/{rel}: system file should not be vendored")
            all_files.append(file_path)

        skill_md = current / SKILL_FILENAME
        if SKILL_FILENAME in filenames and skill_md.is_file() and not skill_md.is_symlink():
            nested = False
            ancestor = current.parent
            while ancestor != source_root and is_within(ancestor, source_root):
                if ancestor in seen_skill_dirs:
                    nested = True
                    break
                ancestor = ancestor.parent
            rel_dir = current.relative_to(source_root).as_posix()
            if nested and not allow_nested_skills:
                errors.append(
                    f"{source_label}/{rel_dir}: nested skill directories are not supported"
                )
            else:
                seen_skill_dirs.add(current)
                skill_dirs.append(current)

    skills: list[SkillScan] = []
    for skill_dir in sorted(skill_dirs, key=lambda p: p.relative_to(source_root).as_posix()):
        rel_dir = skill_dir.relative_to(source_root).as_posix()
        skill_path = f"{source_label}/{rel_dir}"
        name, description = _validate_skill_doc(
            skill_dir / SKILL_FILENAME,
            path_label=skill_path,
            folder_name=skill_dir.name,
            errors=errors,
            warnings=warnings,
            allow_mismatched_names=allow_mismatched_names,
        )
        files = [p for p in all_files if skill_dir in p.parents]
        digest, file_count, byte_count = compute_digest(skill_dir, files)
        skills.append(
            SkillScan(
                name=name,
                rel_dir=rel_dir,
                path=skill_path,
                description=description,
                file_count=file_count,
                bytes=byte_count,
                digest=digest,
            )
        )

    if not skills:
        errors.append(f"{source_label}: no skill folders with {SKILL_FILENAME} were found")

    digest, file_count, byte_count = compute_digest(source_root, all_files)
    return SourceScan(
        source_id=source_id,
        path=source_label,
        skills=skills,
        file_count=file_count,
        bytes=byte_count,
        digest=digest,
    )


# ---------------------------------------------------------------------------
# Catalog and README rendering
# ---------------------------------------------------------------------------


def make_source_entry(
    source: dict[str, Any], scan: SourceScan, commit: str, synced_at: str
) -> dict[str, Any]:
    return {
        "id": source["id"],
        "name": source["name"],
        "repo": source["repo"],
        "url": f"https://github.com/{source['repo']}",
        "ref": source["ref"],
        "category": source["category"],
        "license": source["license"],
        "summary": source["summary"],
        "tags": list(source["tags"]),
        "preferred": bool(source.get("preferred", False)),
        "path": scan.path,
        "commit": commit,
        "synced_at": synced_at,
        "skill_count": len(scan.skills),
        "file_count": scan.file_count,
        "bytes": scan.bytes,
        "digest": scan.digest,
    }


def derive_skill_tags(source_tags: list[str], rel_dir: str) -> list[str]:
    """Combine source tags with valid intermediate folder names as finer facets."""
    tags = list(dict.fromkeys(source_tags))
    parts = rel_dir.split("/")[:-1]
    for part in parts:
        if len(tags) >= MAX_TAGS:
            break
        if part in {"skills", "subskills"}:
            continue
        if not ID_PATTERN.fullmatch(part) or len(part) > MAX_TAG_CHARS:
            continue
        if part not in tags:
            tags.append(part)
    return tags[:MAX_TAGS]


def _skill_rel_dir(source_id: str, path: str) -> str:
    prefix = f"{SKILLS_DIRNAME}/{source_id}/"
    if path.startswith(prefix):
        return path[len(prefix) :]
    return path.rsplit("/", 1)[-1]


def make_skill_entries(
    source_id: str, scan: SourceScan, tags: list[str] | None = None
) -> list[dict[str, Any]]:
    source_tags = list(tags or [])
    name_counts = Counter(skill.name for skill in scan.skills)
    entries = []
    for skill in scan.skills:
        name_is_id = (
            bool(ID_PATTERN.fullmatch(skill.name)) and len(skill.name) <= MAX_SKILL_NAME_CHARS
        )
        skill_id = (
            f"{source_id}/{skill.rel_dir}"
            if name_counts[skill.name] > 1 or not name_is_id
            else f"{source_id}/{skill.name}"
        )
        entries.append(
            {
                "id": skill_id,
                "name": skill.name,
                "source": source_id,
                "path": skill.path,
                "description": skill.description,
                "tags": derive_skill_tags(source_tags, skill.rel_dir),
                "preferred": True,
                "duplicate_of": None,
                "file_count": skill.file_count,
                "bytes": skill.bytes,
                "digest": skill.digest,
            }
        )
    return entries


def apply_skill_metadata(
    sources: list[dict[str, Any]], entries_by_source: dict[str, list[dict[str, Any]]]
) -> None:
    """Refresh tags and duplicate preference flags for every skill entry."""
    for source in sources:
        for entry in entries_by_source.get(source["id"], []):
            rel_dir = _skill_rel_dir(source["id"], str(entry["path"]))
            entry["tags"] = derive_skill_tags(source["tags"], rel_dir)
            entry["preferred"] = True
            entry["duplicate_of"] = None

    ordered = sorted(
        enumerate(sources),
        key=lambda item: (0 if item[1].get("preferred") else 1, item[0]),
    )
    winners: dict[str, dict[str, Any]] = {}
    for _, source in ordered:
        for entry in entries_by_source.get(source["id"], []):
            winner = winners.get(str(entry["name"]))
            if winner is None:
                winners[str(entry["name"])] = entry
            else:
                entry["preferred"] = False
                entry["duplicate_of"] = winner["id"]


def build_expected_skill_entries(
    sources: list[dict[str, Any]], scans: dict[str, SourceScan]
) -> list[dict[str, Any]]:
    entries_by_source: dict[str, list[dict[str, Any]]] = {}
    for source in sources:
        scan = scans.get(source["id"])
        if scan is not None:
            entries_by_source[source["id"]] = make_skill_entries(source["id"], scan, source["tags"])
    apply_skill_metadata(sources, entries_by_source)
    return [entry for source in sources for entry in entries_by_source.get(source["id"], [])]


def assemble_catalog(
    source_entries: list[dict[str, Any]],
    skill_entries: list[dict[str, Any]],
    updated_at: str,
) -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "updated_at": updated_at,
        "source_count": len(source_entries),
        "skill_count": len(skill_entries),
        "total_files": sum(int(entry["file_count"]) for entry in source_entries),
        "total_bytes": sum(int(entry["bytes"]) for entry in source_entries),
        "sources": source_entries,
        "skills": skill_entries,
    }


def dump_catalog(catalog: dict[str, Any]) -> str:
    return json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"


def coverage_status(source_count: int, skill_count: int) -> str:
    if source_count >= COVERAGE_MIN_SOURCES and skill_count >= COVERAGE_MIN_SKILLS:
        return "Covered"
    return "Under-covered"


def _render_coverage_table(catalog: dict[str, Any]) -> list[str]:
    sources = catalog["sources"]
    skills = catalog["skills"]
    stats: dict[str, dict[str, int]] = {}
    category_by_source: dict[str, str] = {}
    for source in sources:
        category = str(source["category"])
        category_by_source[str(source["id"])] = category
        bucket = stats.setdefault(category, {"sources": 0, "skills": 0})
        bucket["sources"] += 1
    for skill in skills:
        category = category_by_source.get(str(skill.get("source", "")))
        if category is not None:
            stats[category]["skills"] += 1

    lines = [
        "### Coverage by category",
        "",
        "| Category | Sources | Skills | Status |",
        "| --- | ---: | ---: | --- |",
    ]
    for category in sorted(stats):
        bucket = stats[category]
        lines.append(
            f"| {category} | {bucket['sources']} | {bucket['skills']} | "
            f"{coverage_status(bucket['sources'], bucket['skills'])} |"
        )
    return lines


def render_catalog_block(catalog: dict[str, Any]) -> str:
    sources = catalog.get("sources", [])
    skills = catalog.get("skills", [])
    if not all(isinstance(entry, dict) for entry in sources + skills):
        raise SyncError("cannot render README catalog block: catalog structure is invalid")

    lines = [
        (
            f"**{catalog.get('source_count', len(sources))} sources · "
            f"{catalog.get('skill_count', len(skills))} skills · "
            f"{int(catalog.get('total_files', 0)):,} files · "
            f"{human_size(int(catalog.get('total_bytes', 0)))}** · "
            f"Last upstream update: {str(catalog.get('updated_at', ''))[:10]}"
        ),
        "",
        "| Source | Category | Skills | License | Tags | Upstream | Synced |",
        "| --- | --- | ---: | --- | --- | --- | --- |",
    ]
    for source in sources:
        tags = ", ".join(str(tag) for tag in source.get("tags", []))
        lines.append(
            "| [{name}]({path}) | {category} | {skill_count} | {license} | {tags} | "
            "[{repo}]({url}) `{commit}` | {synced} |".format(
                name=source["name"],
                path=source["path"],
                category=source["category"],
                skill_count=source["skill_count"],
                license=source["license"],
                tags=tags,
                repo=source["repo"],
                url=source["url"],
                commit=short_commit(str(source["commit"])),
                synced=str(source["synced_at"])[:10],
            )
        )

    lines.extend(["", *_render_coverage_table(catalog), ""])

    by_source: dict[str, list[dict[str, Any]]] = {source["id"]: [] for source in sources}
    skills_by_id: dict[str, dict[str, Any]] = {}
    duplicate_targets: set[str] = set()
    for skill in skills:
        if skill.get("source") in by_source:
            by_source[skill["source"]].append(skill)
        if isinstance(skill.get("id"), str):
            skills_by_id[skill["id"]] = skill
        if skill.get("duplicate_of"):
            duplicate_targets.add(str(skill["duplicate_of"]))

    for source in sources:
        source_skills = by_source.get(source["id"], [])
        summary = html.escape(str(source.get("summary", "")), quote=False)
        lines.extend(
            [
                "<details>",
                (
                    f"<summary><strong>{html.escape(str(source['name']), quote=False)}</strong> — "
                    f"{len(source_skills)} skills · {summary}</summary>"
                ),
                "",
                "| Skill | Folder | Tags | Notes |",
                "| --- | --- | --- | --- |",
            ]
        )
        for skill in source_skills:
            tags = ", ".join(str(tag) for tag in skill.get("tags", []))
            note = ""
            duplicate_of = skill.get("duplicate_of")
            if duplicate_of:
                target = skills_by_id.get(str(duplicate_of))
                if target is not None:
                    note = f"duplicate of [{target['name']}]({target['path']}/{SKILL_FILENAME})"
                else:
                    note = f"duplicate of {duplicate_of}"
            elif skill.get("id") in duplicate_targets:
                note = "preferred copy"
            lines.append(
                f"| [{skill['name']}]({skill['path']}/{SKILL_FILENAME}) | "
                f"`{skill['path']}` | {tags} | {note} |"
            )
        lines.extend(["", "</details>", ""])

    return "\n".join(lines).rstrip("\n")


def extract_catalog_block(readme_text: str) -> tuple[str, str | None]:
    text = readme_text.replace("\r\n", "\n")
    starts = text.count(CATALOG_START)
    ends = text.count(CATALOG_END)
    if starts != 1 or ends != 1:
        return "", f"expected exactly one {CATALOG_START} and one {CATALOG_END} marker"
    start = text.index(CATALOG_START) + len(CATALOG_START)
    end = text.index(CATALOG_END)
    if end < start:
        return "", "catalog markers are in the wrong order"
    return text[start:end], None


def replace_catalog_block(readme_text: str, block: str) -> str:
    start_marker = readme_text.index(CATALOG_START) + len(CATALOG_START)
    end_marker = readme_text.index(CATALOG_END)
    return readme_text[:start_marker] + "\n" + block + "\n" + readme_text[end_marker:]


# ---------------------------------------------------------------------------
# Static security audit
# ---------------------------------------------------------------------------


def _iter_script_files(root: Path) -> list[Path]:
    files: list[Path] = []
    if not root.is_dir() or root.is_symlink():
        return files
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        current = Path(dirpath)
        kept_dirs: list[str] = []
        for dirname in sorted(dirnames):
            if (current / dirname).is_symlink():
                continue
            kept_dirs.append(dirname)
        dirnames[:] = kept_dirs
        for filename in sorted(filenames):
            path = current / filename
            if path.is_symlink():
                continue
            if path.suffix.lower() in SCRIPT_EXTENSIONS:
                files.append(path)
    return files


def build_audit(
    sources: list[dict[str, Any]],
    roots: dict[str, Path | None],
    updated_at: str,
) -> dict[str, Any]:
    """Scan bundled script files for heuristic risk patterns."""
    findings: list[dict[str, Any]] = []
    script_count = 0
    for source in sources:
        root = roots.get(source["id"])
        if root is None:
            continue
        for path in _iter_script_files(root):
            try:
                data = path.read_bytes()
            except OSError:
                continue
            if b"\x00" in data[:8192]:
                continue
            script_count += 1
            text = data.decode("utf-8", errors="replace")
            rel_path = f"{SKILLS_DIRNAME}/{source['id']}/{path.relative_to(root).as_posix()}"
            for line_number, line in enumerate(text.splitlines(), start=1):
                for rule, severity, pattern in SCRIPT_RULES:
                    if pattern.search(line) is None:
                        continue
                    normalized = " ".join(line.strip()[: AUDIT_EXCERPT_CHARS * 4].split())
                    findings.append(
                        {
                            "path": rel_path,
                            "rule": rule,
                            "severity": severity,
                            "line": line_number,
                            "excerpt": normalized[:AUDIT_EXCERPT_CHARS],
                        }
                    )
    findings.sort(key=lambda item: (item["path"], item["line"], item["rule"]))
    by_severity = {severity: 0 for severity in AUDIT_SEVERITIES}
    by_rule_counter: Counter[str] = Counter()
    for finding in findings:
        by_severity[finding["severity"]] += 1
        by_rule_counter[finding["rule"]] += 1
    return {
        "schema_version": AUDIT_SCHEMA_VERSION,
        "updated_at": updated_at,
        "script_files_scanned": script_count,
        "finding_count": len(findings),
        "findings_by_severity": by_severity,
        "findings_by_rule": {rule: by_rule_counter[rule] for rule in sorted(by_rule_counter)},
        "findings": findings,
    }


def dump_audit(audit: dict[str, Any]) -> str:
    return json.dumps(audit, indent=2, ensure_ascii=False) + "\n"


def audit_summary(audit: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": audit.get("schema_version"),
        "updated_at": audit.get("updated_at"),
        "script_files_scanned": audit.get("script_files_scanned", 0),
        "finding_count": audit.get("finding_count", 0),
        "findings_by_severity": audit.get("findings_by_severity", {}),
        "findings_by_rule": audit.get("findings_by_rule", {}),
    }


# ---------------------------------------------------------------------------
# Static search site
# ---------------------------------------------------------------------------


SITE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Skills Collection — Search</title>
<style>
:root {
  --bg: #f4f6f9;
  --surface: #ffffff;
  --surface-muted: #eef2f7;
  --text: #16202b;
  --muted: #4d5b6b;
  --border: #d7dee8;
  --accent: #145da0;
  --accent-strong: #0e4a82;
  --accent-soft: #e6f0fb;
  --green: #0b663c;
  --green-soft: #e2f4ea;
  --amber: #7a4a00;
  --amber-soft: #fdf0d5;
  --danger: #9a2b2b;
  --danger-soft: #fbe7e7;
  --radius: 14px;
  --shadow: 0 8px 24px rgba(16, 32, 53, 0.07);
  --font: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0d1218;
    --surface: #151c25;
    --surface-muted: #1d2733;
    --text: #e9eef5;
    --muted: #a9b7c8;
    --border: #2b3949;
    --accent: #7cb7f0;
    --accent-strong: #a7cff7;
    --accent-soft: #17314c;
    --green: #7fd6a6;
    --green-soft: #133326;
    --amber: #f0c475;
    --amber-soft: #3a2c12;
    --danger: #f3a1a1;
    --danger-soft: #3b1b1b;
    --shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
  }
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font);
  line-height: 1.55;
}
a { color: var(--accent); }
a:hover { color: var(--accent-strong); }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
.skip-link {
  position: absolute;
  left: -9999px;
  top: 0;
  z-index: 10;
  background: var(--surface);
  color: var(--text);
  padding: 0.6rem 1rem;
  border-radius: 0 0 8px 0;
}
.skip-link:focus { left: 0; }
.wrap { width: min(1180px, calc(100% - 2rem)); margin-inline: auto; }
.hero {
  background:
    radial-gradient(900px 320px at 88% -10%, rgba(124, 183, 240, 0.28), transparent 60%),
    radial-gradient(700px 280px at 8% 120%, rgba(127, 214, 166, 0.16), transparent 60%),
    #10243f;
  color: #f4f8fd;
  padding: 2.7rem 0 2.2rem;
}
.hero h1 { margin: 0.15rem 0 0.55rem; font-size: clamp(1.9rem, 1.4rem + 2vw, 2.8rem); line-height: 1.15; letter-spacing: -0.02em; }
.eyebrow { margin: 0; text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.78rem; font-weight: 700; color: #a9c9a9; }
.lede { margin: 0; max-width: 70ch; font-size: 1.03rem; color: #d4e0ee; }
.hero-meta { margin: 1rem 0 0; font-size: 0.9rem; color: #b9c9dc; }
.hero-meta a { color: #cfe4fb; }
main { padding: 1.4rem 0 2.6rem; }
.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
}
.controls {
  display: grid;
  grid-template-columns: minmax(220px, 1.6fr) repeat(3, minmax(130px, 1fr));
  gap: 0.9rem 1rem;
  padding: 1.1rem;
  align-items: end;
}
.field { display: flex; flex-direction: column; gap: 0.35rem; min-width: 0; }
.field label { font-size: 0.82rem; font-weight: 700; color: var(--muted); letter-spacing: 0.01em; }
input[type="search"], select {
  width: 100%;
  min-height: 42px;
  padding: 0.55rem 0.7rem;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: var(--surface);
  color: var(--text);
  font: inherit;
  font-size: 0.95rem;
}
input[type="search"]:focus, select:focus { border-color: var(--accent); }
.field-check { justify-content: end; padding-bottom: 0.55rem; }
.check { display: inline-flex; align-items: center; gap: 0.5rem; font-size: 0.93rem; font-weight: 600; color: var(--text); cursor: pointer; }
.check input { width: 1.1rem; height: 1.1rem; accent-color: var(--accent); }
.field-actions { justify-content: end; }
button {
  min-height: 42px;
  padding: 0.55rem 0.95rem;
  border-radius: 10px;
  border: 1px solid transparent;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
}
.button-primary { background: var(--accent); color: #ffffff; }
.button-primary:hover { background: var(--accent-strong); }
.button-secondary { background: var(--surface-muted); color: var(--text); border-color: var(--border); }
.button-secondary:hover { border-color: var(--accent); }
.status-row { display: flex; justify-content: space-between; align-items: center; margin: 1rem 0 0.8rem; }
#status { margin: 0; color: var(--muted); font-size: 0.92rem; }
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(min(100%, 310px), 1fr));
  gap: 1rem;
}
.card {
  display: flex;
  flex-direction: column;
  gap: 0.65rem;
  min-width: 0;
  padding: 1.1rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
}
.card-head { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 0.5rem; }
.card-title { margin: 0; font-size: 1.08rem; line-height: 1.3; overflow-wrap: anywhere; }
.card-title a { color: var(--text); text-decoration: none; }
.card-title a:hover { color: var(--accent); text-decoration: underline; }
.badges { display: flex; flex-wrap: wrap; gap: 0.35rem; }
.badge { display: inline-flex; align-items: center; padding: 0.16rem 0.5rem; border-radius: 999px; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.02em; white-space: nowrap; }
.badge-preferred { background: var(--green-soft); color: var(--green); }
.badge-duplicate { background: var(--amber-soft); color: var(--amber); }
.card-meta { display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 0; font-size: 0.83rem; color: var(--muted); }
.dot { opacity: 0.65; }
.duplicate-note { margin: 0; font-size: 0.8rem; color: var(--amber); overflow-wrap: anywhere; }
.card-description { margin: 0; font-size: 0.92rem; color: var(--text); overflow-wrap: anywhere; display: -webkit-box; -webkit-line-clamp: 5; -webkit-box-orient: vertical; overflow: hidden; }
.tag-row { display: flex; flex-wrap: wrap; gap: 0.3rem; }
.tag { display: inline-block; padding: 0.1rem 0.45rem; border-radius: 6px; background: var(--surface-muted); color: var(--muted); font-size: 0.75rem; font-weight: 600; }
.card-path { margin: 0; color: var(--muted); font-size: 0.78rem; overflow-wrap: anywhere; }
.card-path code { font-family: var(--mono); }
.card-actions { display: flex; flex-wrap: wrap; gap: 0.85rem; margin-top: auto; padding-top: 0.3rem; font-size: 0.84rem; font-weight: 600; }
.empty { margin: 1.4rem 0; padding: 1.5rem; text-align: center; color: var(--muted); background: var(--surface); border: 1px dashed var(--border); border-radius: var(--radius); }
.more-row { display: flex; justify-content: center; margin: 1.4rem 0 0; }
.site-footer { border-top: 1px solid var(--border); background: var(--surface); padding: 1.4rem 0 2rem; color: var(--muted); font-size: 0.88rem; }
.site-footer p { margin: 0.2rem 0; }
.site-footer strong { color: var(--text); }
.audit-rules { font-family: var(--mono); font-size: 0.8rem; overflow-wrap: anywhere; }
.footer-meta { opacity: 0.9; }
@media (max-width: 880px) {
  .controls { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .field-search { grid-column: 1 / -1; }
}
@media (max-width: 560px) {
  .wrap { width: min(100% - 1.25rem, 1180px); }
  .hero { padding: 2rem 0 1.7rem; }
  .controls { grid-template-columns: 1fr; }
  .field-check { padding-bottom: 0; }
  .field-actions { justify-content: stretch; }
  .field-actions button { width: 100%; }
}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="hero">
  <div class="wrap">
    <p class="eyebrow">Curated open-source skills</p>
    <h1>Skills Collection</h1>
    <p class="lede">__SUMMARY__</p>
    <p class="hero-meta">Last upstream update: __UPDATED__ · <a href="__REPO_URL__/blob/main/README.md">README</a> · <a href="__REPO_URL__/blob/main/catalog.json">catalog.json</a> · <a href="__REPO_URL__/blob/main/audit.json">audit.json</a></p>
  </div>
</header>
<main id="main" class="wrap">
  <noscript><p class="notice">Search and filters require JavaScript. The README, catalog.json, and audit.json links above remain available.</p></noscript>
  <section class="panel controls" aria-label="Search and filters">
    <div class="field field-search">
      <label for="search">Search skills</label>
      <input id="search" type="search" placeholder="Name, description, tag, source, or path" autocomplete="off" spellcheck="false">
    </div>
    <div class="field">
      <label for="category">Category</label>
      <select id="category">__CATEGORY_OPTIONS__</select>
    </div>
    <div class="field">
      <label for="source">Source</label>
      <select id="source">__SOURCE_OPTIONS__</select>
    </div>
    <div class="field">
      <label for="tag">Tag</label>
      <select id="tag">__TAG_OPTIONS__</select>
    </div>
    <div class="field field-check">
      <label class="check"><input id="hide-duplicates" type="checkbox"> <span>Hide duplicate skills</span></label>
    </div>
    <div class="field field-actions">
      <button type="button" id="reset" class="button-secondary">Reset filters</button>
    </div>
  </section>
  <div class="status-row">
    <p id="status" role="status" aria-live="polite"></p>
  </div>
  <section id="results" class="grid" aria-label="Matching skills"></section>
  <p id="empty" class="empty" hidden>No skills match your search and filters.</p>
  <div class="more-row">
    <button type="button" id="load-more" class="button-primary" hidden>Load more skills</button>
  </div>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p><strong>Static security audit:</strong> __AUDIT_SUMMARY__</p>
    <p class="audit-rules">__AUDIT_RULES__</p>
    <p class="footer-meta">Findings are heuristic review signals, not proof of malicious behaviour. Generated from catalog.json and audit.json.</p>
  </div>
</footer>
<script id="collection-data" type="application/json">__DATA_JSON__</script>
<script>
(() => {
  "use strict";
  const REPO_URL = "__SITE_REPO_URL__";
  const PAGE_SIZE = 120;
  const data = JSON.parse(document.getElementById("collection-data").textContent);
  const catalog = data.catalog || { sources: [], skills: [] };
  const sourcesById = new Map((catalog.sources || []).map((source) => [source.id, source]));
  const skills = (catalog.skills || []).map((skill) => {
    const source = sourcesById.get(skill.source) || {};
    return {
      id: skill.id,
      name: skill.name,
      sourceId: skill.source,
      sourceName: source.name || skill.source,
      category: source.category || "",
      path: skill.path,
      description: skill.description || "",
      tags: Array.isArray(skill.tags) ? skill.tags : [],
      duplicateOf: skill.duplicate_of || null,
      preferredCopy: false,
      searchText: ""
    };
  });
  const duplicateTargets = new Set();
  for (const skill of skills) {
    if (skill.duplicateOf) duplicateTargets.add(skill.duplicateOf);
  }
  const byId = new Map();
  for (const skill of skills) {
    skill.preferredCopy = duplicateTargets.has(skill.id) && !skill.duplicateOf;
    skill.searchText = [skill.name, skill.description, skill.tags.join(" "), skill.sourceName, skill.sourceId, skill.category, skill.path].join(" ").toLowerCase();
    byId.set(skill.id, skill);
  }
  const searchInput = document.getElementById("search");
  const categorySelect = document.getElementById("category");
  const sourceSelect = document.getElementById("source");
  const tagSelect = document.getElementById("tag");
  const hideDuplicatesInput = document.getElementById("hide-duplicates");
  const resultsEl = document.getElementById("results");
  const emptyEl = document.getElementById("empty");
  const statusEl = document.getElementById("status");
  const loadMoreButton = document.getElementById("load-more");
  const resetButton = document.getElementById("reset");
  let filtered = [];
  let rendered = 0;

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function githubUrl(kind, path) {
    const encoded = String(path || "").split("/").map(encodeURIComponent).join("/");
    return REPO_URL + "/" + kind + "/main/" + encoded;
  }

  function renderCard(skill) {
    const card = el("article", "card");
    const head = el("div", "card-head");
    const title = el("h2", "card-title");
    const link = el("a", "", skill.name);
    link.href = githubUrl("blob", skill.path) + "/SKILL.md";
    link.target = "_blank";
    link.rel = "noopener";
    title.append(link);
    head.append(title);
    const badges = el("div", "badges");
    if (skill.preferredCopy) badges.append(el("span", "badge badge-preferred", "Preferred copy"));
    if (skill.duplicateOf) badges.append(el("span", "badge badge-duplicate", "Duplicate"));
    if (badges.childNodes.length) head.append(badges);
    card.append(head);

    const meta = el("p", "card-meta");
    meta.append(el("span", "", skill.sourceName));
    if (skill.category) {
      meta.append(el("span", "dot", "·"));
      meta.append(el("span", "", skill.category));
    }
    card.append(meta);

    if (skill.duplicateOf) {
      const target = byId.get(skill.duplicateOf);
      const label = target ? target.name + " (" + target.id + ")" : skill.duplicateOf;
      card.append(el("p", "duplicate-note", "Duplicate of " + label));
    }

    card.append(el("p", "card-description", skill.description));

    if (skill.tags.length) {
      const tagRow = el("div", "tag-row");
      for (const tag of skill.tags) tagRow.append(el("span", "tag", tag));
      card.append(tagRow);
    }

    const pathLine = el("p", "card-path");
    pathLine.append(el("code", "", skill.path));
    card.append(pathLine);

    const actions = el("div", "card-actions");
    const folderLink = el("a", "", "Browse folder");
    folderLink.href = githubUrl("tree", skill.path);
    folderLink.target = "_blank";
    folderLink.rel = "noopener";
    const skillLink = el("a", "", "Open SKILL.md");
    skillLink.href = githubUrl("blob", skill.path) + "/SKILL.md";
    skillLink.target = "_blank";
    skillLink.rel = "noopener";
    actions.append(folderLink, skillLink);
    card.append(actions);
    return card;
  }

  function updateStatus() {
    if (filtered.length === 0) {
      statusEl.textContent = "Showing 0 of " + skills.length + " skills.";
      return;
    }
    statusEl.textContent = "Showing " + rendered + " of " + filtered.length + " matching skills (" + skills.length + " total).";
  }

  function renderMore() {
    const next = filtered.slice(rendered, rendered + PAGE_SIZE);
    if (next.length === 0) {
      loadMoreButton.hidden = true;
      updateStatus();
      return;
    }
    const fragment = document.createDocumentFragment();
    for (const skill of next) fragment.append(renderCard(skill));
    resultsEl.append(fragment);
    rendered += next.length;
    loadMoreButton.hidden = rendered >= filtered.length;
    updateStatus();
  }

  function applyFilters() {
    const terms = searchInput.value.trim().toLowerCase().split(/\\s+/).filter(Boolean);
    const category = categorySelect.value;
    const source = sourceSelect.value;
    const tag = tagSelect.value;
    const hideDuplicates = hideDuplicatesInput.checked;
    filtered = skills.filter((skill) => {
      if (category && skill.category !== category) return false;
      if (source && skill.sourceId !== source) return false;
      if (tag && !skill.tags.includes(tag)) return false;
      if (hideDuplicates && skill.duplicateOf) return false;
      if (terms.length && !terms.every((term) => skill.searchText.includes(term))) return false;
      return true;
    });
    rendered = 0;
    resultsEl.replaceChildren();
    emptyEl.hidden = filtered.length !== 0;
    resultsEl.hidden = filtered.length === 0;
    loadMoreButton.hidden = true;
    renderMore();
  }

  function resetFilters() {
    searchInput.value = "";
    categorySelect.value = "";
    sourceSelect.value = "";
    tagSelect.value = "";
    hideDuplicatesInput.checked = false;
    applyFilters();
  }

  searchInput.addEventListener("input", applyFilters);
  categorySelect.addEventListener("change", applyFilters);
  sourceSelect.addEventListener("change", applyFilters);
  tagSelect.addEventListener("change", applyFilters);
  hideDuplicatesInput.addEventListener("change", applyFilters);
  loadMoreButton.addEventListener("click", renderMore);
  resetButton.addEventListener("click", resetFilters);
  applyFilters();
})();
</script>
</body>
</html>
"""


def _render_options(options: list[tuple[str, str]]) -> str:
    return "\n".join(
        f'<option value="{html.escape(value, quote=True)}">{html.escape(label)}</option>'
        for value, label in options
    )


def render_site(catalog: dict[str, Any], audit: dict[str, Any]) -> str:
    """Render the deterministic, self-contained GitHub Pages search UI."""
    sources = catalog.get("sources")
    skills = catalog.get("skills")
    if (
        not isinstance(sources, list)
        or not isinstance(skills, list)
        or not all(isinstance(entry, dict) for entry in [*sources, *skills])
    ):
        raise SyncError("cannot render site: catalog structure is invalid")
    try:
        summary = (
            f"{int(catalog['source_count']):,} sources · "
            f"{int(catalog['skill_count']):,} skills · "
            f"{int(catalog['total_files']):,} files · "
            f"{human_size(int(catalog['total_bytes']))}"
        )
        updated = str(catalog["updated_at"])[:10]
        categories = sorted({str(source["category"]) for source in sources})
        tag_values = sorted(
            {str(tag) for skill in skills for tag in skill.get("tags", [])}
            | {str(tag) for source in sources for tag in source.get("tags", [])}
        )
        source_options = [(str(source["id"]), str(source["name"])) for source in sources]
    except (KeyError, TypeError, ValueError) as exc:
        raise SyncError("cannot render site: catalog entries are incomplete") from exc

    summary_data = audit_summary(audit)
    severity = summary_data.get("findings_by_severity") or {}
    by_rule = summary_data.get("findings_by_rule") or {}
    audit_footer = (
        f"{int(summary_data.get('script_files_scanned', 0)):,} script files scanned · "
        f"{int(summary_data.get('finding_count', 0)):,} findings "
        f"({int(severity.get('high', 0)):,} high, "
        f"{int(severity.get('medium', 0)):,} medium, "
        f"{int(severity.get('low', 0)):,} low)"
    )
    if by_rule:
        rules_text = "Rules triggered: " + ", ".join(
            f"{rule} ({count})" for rule, count in sorted(by_rule.items())
        )
    else:
        rules_text = "No script findings matched the configured rules."

    payload = json.dumps(
        {"catalog": catalog, "audit": summary_data},
        ensure_ascii=False,
        separators=(",", ":"),
    )
    payload = payload.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")

    replacements = {
        "__SUMMARY__": html.escape(summary, quote=False),
        "__UPDATED__": html.escape(updated, quote=False),
        "__REPO_URL__": html.escape(SITE_REPO_URL, quote=True),
        "__SITE_REPO_URL__": SITE_REPO_URL,
        "__CATEGORY_OPTIONS__": _render_options(
            [("", "All categories"), *((c, c) for c in categories)]
        ),
        "__SOURCE_OPTIONS__": _render_options([("", "All sources"), *source_options]),
        "__TAG_OPTIONS__": _render_options([("", "All tags"), *((tag, tag) for tag in tag_values)]),
        "__AUDIT_SUMMARY__": html.escape(audit_footer, quote=False),
        "__AUDIT_RULES__": html.escape(rules_text, quote=False),
    }
    page = SITE_TEMPLATE
    for token, value in replacements.items():
        page = page.replace(token, value)
    return page.replace("__DATA_JSON__", payload)


# ---------------------------------------------------------------------------
# Offline validation
# ---------------------------------------------------------------------------


def read_catalog(repo_root: Path) -> tuple[dict[str, Any] | None, list[str]]:
    path = repo_root / CATALOG_FILE
    if not path.is_file():
        return None, [f"{CATALOG_FILE} is missing"]
    try:
        text = path.read_text(encoding="utf-8")
        catalog = json.loads(text)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return None, [f"{CATALOG_FILE}: cannot parse JSON: {exc}"]
    if not isinstance(catalog, dict):
        return None, [f"{CATALOG_FILE}: root must be a JSON object"]
    return catalog, []


def read_audit(repo_root: Path) -> tuple[dict[str, Any] | None, str, list[str]]:
    path = repo_root / AUDIT_FILE
    if not path.is_file():
        return None, "", [f"{AUDIT_FILE} is missing"]
    try:
        text = path.read_text(encoding="utf-8")
        audit = json.loads(text)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return None, "", [f"{AUDIT_FILE}: cannot parse JSON: {exc}"]
    if not isinstance(audit, dict):
        return None, "", [f"{AUDIT_FILE}: root must be a JSON object"]
    return audit, text, []


def _check_audit_file(
    audit: dict[str, Any],
    audit_text: str,
    expected: dict[str, Any] | None,
    errors: list[str],
) -> None:
    if dump_audit(audit) != audit_text:
        errors.append(
            f"{AUDIT_FILE}: file is not canonically formatted; run: "
            "python scripts/skills_sync.py sync"
        )
    if audit.get("schema_version") != AUDIT_SCHEMA_VERSION:
        errors.append(f"{AUDIT_FILE}: schema_version must be {AUDIT_SCHEMA_VERSION}")
    if expected is not None and audit != expected:
        errors.append(
            f"{AUDIT_FILE}: content is out of date; run: python scripts/skills_sync.py sync"
        )


def _check_license_text(
    path: Path, repo_root: Path, source: dict[str, Any], errors: list[str]
) -> None:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        errors.append(f"cannot read license file {path}: {exc}")
        return
    label = path.relative_to(repo_root).as_posix()
    if not text.strip():
        errors.append(f"{label}: license file is empty")
        return
    lowered = text.lower()
    license_id = str(source["license"]).lower()
    if license_id.startswith("mit") and "mit license" not in lowered:
        errors.append(
            f"{label}: does not contain the MIT License text expected for '{source['id']}'"
        )
    elif license_id.startswith("apache-2.0") and (
        "apache license" not in lowered or "version 2.0" not in lowered
    ):
        errors.append(
            f"{label}: does not contain the Apache License 2.0 text expected for '{source['id']}'"
        )


def check_license_coverage(
    source: dict[str, Any],
    source_root: Path,
    scan: SourceScan,
    repo_root: Path,
    errors: list[str],
) -> None:
    if source.get("license") == NOASSERTION_LICENSE:
        return
    root_licenses = sorted(
        p for p in source_root.iterdir() if p.is_file() and LICENSE_FILE_PATTERN.match(p.name)
    )
    if root_licenses:
        for license_path in root_licenses:
            _check_license_text(license_path, repo_root, source, errors)
        return
    prefix = f"{SKILLS_DIRNAME}/{source['id']}/"
    for skill in scan.skills:
        skill_dir = source_root / PurePosixPath(skill.path).relative_to(prefix)
        license_files = sorted(
            p for p in skill_dir.iterdir() if p.is_file() and LICENSE_FILE_PATTERN.match(p.name)
        )
        if not license_files:
            errors.append(
                f"{skill.path}: no license file found (add a source-level LICENSE or a per-skill license)"
            )
            continue
        for license_path in license_files:
            _check_license_text(license_path, repo_root, source, errors)


def _check_catalog(
    manifest: dict[str, Any],
    scans: dict[str, SourceScan],
    catalog: dict[str, Any],
    catalog_text: str,
    errors: list[str],
) -> bool:
    """Compare catalog.json with the manifest and the scanned tree. Returns True when renderable."""
    expected_source_keys = set(SOURCE_ENTRY_KEYS)
    expected_skill_keys = set(SKILL_ENTRY_KEYS)

    if dump_catalog(catalog) != catalog_text:
        errors.append(
            f"{CATALOG_FILE}: file is not canonically formatted; run: python scripts/skills_sync.py sync"
        )
    if catalog.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"{CATALOG_FILE}: schema_version must be {SCHEMA_VERSION}")

    for key in ("source_count", "skill_count", "total_files", "total_bytes"):
        if not isinstance(catalog.get(key), int) or isinstance(catalog.get(key), bool):
            errors.append(f"{CATALOG_FILE}: '{key}' must be an integer")
    updated_at = catalog.get("updated_at")
    if not isinstance(updated_at, str) or not TIMESTAMP_PATTERN.fullmatch(updated_at):
        errors.append(f"{CATALOG_FILE}: 'updated_at' must be an ISO 8601 UTC timestamp")

    catalog_sources = catalog.get("sources")
    catalog_skills = catalog.get("skills")
    if not isinstance(catalog_sources, list) or not all(
        isinstance(e, dict) for e in catalog_sources
    ):
        errors.append(f"{CATALOG_FILE}: 'sources' must be a list of objects")
        return False
    if not isinstance(catalog_skills, list) or not all(isinstance(e, dict) for e in catalog_skills):
        errors.append(f"{CATALOG_FILE}: 'skills' must be a list of objects")
        return False

    manifest_ids = [source["id"] for source in manifest["sources"]]
    catalog_ids = [entry.get("id") for entry in catalog_sources]
    if catalog_ids != manifest_ids:
        errors.append(
            f"{CATALOG_FILE}: source list does not match {MANIFEST_FILE} "
            "(run a full sync after changing the manifest)"
        )

    synced_values: list[str] = []
    for entry in catalog_sources:
        source_id = entry.get("id")
        if set(entry) != expected_source_keys:
            errors.append(f"{CATALOG_FILE}: source '{source_id}' has unexpected or missing fields")
        commit = entry.get("commit")
        if not isinstance(commit, str) or not COMMIT_PATTERN.fullmatch(commit):
            errors.append(f"{CATALOG_FILE}: source '{source_id}' has an invalid commit")
        synced_at = entry.get("synced_at")
        if not isinstance(synced_at, str) or not TIMESTAMP_PATTERN.fullmatch(synced_at):
            errors.append(f"{CATALOG_FILE}: source '{source_id}' has an invalid synced_at")
        else:
            synced_values.append(synced_at)

    if (
        len(synced_values) == len(catalog_sources)
        and synced_values
        and updated_at != max(synced_values)
    ):
        errors.append(f"{CATALOG_FILE}: 'updated_at' must equal the newest source synced_at value")

    sources_by_id = {source["id"]: source for source in manifest["sources"]}
    for entry in catalog_sources:
        source = sources_by_id.get(entry.get("id"))
        scan = scans.get(entry.get("id"))
        if source is None or scan is None:
            continue
        expected = make_source_entry(
            source,
            scan,
            str(entry.get("commit", "")),
            str(entry.get("synced_at", "")),
        )
        for field_name in (
            "name",
            "repo",
            "url",
            "ref",
            "category",
            "license",
            "summary",
            "tags",
            "preferred",
            "path",
        ):
            if entry.get(field_name) != expected[field_name]:
                errors.append(
                    f"{CATALOG_FILE}: source '{source['id']}' field '{field_name}' is out of date "
                    "(run: python scripts/skills_sync.py sync)"
                )
        for field_name in ("skill_count", "file_count", "bytes", "digest"):
            if entry.get(field_name) != expected[field_name]:
                errors.append(
                    f"{CATALOG_FILE}: source '{source['id']}' field '{field_name}' does not match "
                    "the files on disk; run a full sync"
                )

    # Expected skill list built from disk scans.
    expected_skills = build_expected_skill_entries(manifest["sources"], scans)

    catalog_skill_ids = [entry.get("id") for entry in catalog_skills]
    duplicate_ids = sorted({sid for sid in catalog_skill_ids if catalog_skill_ids.count(sid) > 1})
    if duplicate_ids:
        errors.append(
            f"{CATALOG_FILE}: duplicate skill ids: {', '.join(str(i) for i in duplicate_ids[:10])}"
        )

    if len(scans) == len(manifest["sources"]):
        expected_by_id = {entry["id"]: entry for entry in expected_skills}
        catalog_by_id = {entry.get("id"): entry for entry in catalog_skills}
        missing = [sid for sid in expected_by_id if sid not in catalog_by_id]
        extra = [sid for sid in catalog_by_id if sid not in expected_by_id]
        if missing:
            errors.append(f"{CATALOG_FILE}: missing skills: {', '.join(missing[:10])}")
        if extra:
            errors.append(
                f"{CATALOG_FILE}: unknown skills: {', '.join(str(i) for i in extra[:10])}"
            )
        for skill_id, expected_entry in expected_by_id.items():
            actual = catalog_by_id.get(skill_id)
            if actual is None:
                continue
            if set(actual) != expected_skill_keys:
                errors.append(
                    f"{CATALOG_FILE}: skill '{skill_id}' has unexpected or missing fields"
                )
            differing = [
                key
                for key in SKILL_ENTRY_KEYS
                if key in actual and actual.get(key) != expected_entry[key]
            ]
            if differing:
                errors.append(
                    f"{CATALOG_FILE}: skill '{skill_id}' is out of date: {', '.join(differing)}"
                )
        if (
            not missing
            and not extra
            and catalog_skill_ids != [entry["id"] for entry in expected_skills]
        ):
            errors.append(f"{CATALOG_FILE}: skills are not in the expected order; run a full sync")

    # Summary counters must agree with the catalog itself.
    if catalog.get("source_count") != len(catalog_sources):
        errors.append(f"{CATALOG_FILE}: 'source_count' does not match the number of sources")
    if catalog.get("skill_count") != len(catalog_skills):
        errors.append(f"{CATALOG_FILE}: 'skill_count' does not match the number of skills")
    numeric_sources = all(
        isinstance(entry.get("file_count"), int) and isinstance(entry.get("bytes"), int)
        for entry in catalog_sources
    )
    if numeric_sources:
        if catalog.get("total_files") != sum(int(e["file_count"]) for e in catalog_sources):
            errors.append(
                f"{CATALOG_FILE}: 'total_files' does not match the sum of source file counts"
            )
        if catalog.get("total_bytes") != sum(int(e["bytes"]) for e in catalog_sources):
            errors.append(
                f"{CATALOG_FILE}: 'total_bytes' does not match the sum of source byte counts"
            )
    if (
        numeric_sources
        and isinstance(catalog.get("skill_count"), int)
        and catalog["skill_count"] != sum(int(e.get("skill_count", 0)) for e in catalog_sources)
    ):
        errors.append(
            f"{CATALOG_FILE}: 'skill_count' does not match the sum of source skill counts"
        )

    try:
        render_catalog_block(catalog)
    except (KeyError, TypeError, ValueError, SyncError):
        errors.append(
            f"{CATALOG_FILE}: cannot render the README catalog block from the catalog data"
        )
        return False
    return True


def run_checks(repo_root: Path) -> tuple[list[str], list[str]]:
    """Validate the whole collection offline. Returns (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    manifest, manifest_errors = read_manifest(repo_root)
    errors.extend(manifest_errors)

    for rel_path in REQUIRED_FILES:
        if not (repo_root / rel_path).is_file():
            errors.append(f"required file is missing: {rel_path}")

    docs_dir = repo_root / "docs"
    if docs_dir.is_dir():
        allowed_docs = {PurePosixPath(p).name for p in REQUIRED_DOCS} | OPTIONAL_DOCS
        for entry in sorted(docs_dir.iterdir(), key=lambda p: p.name):
            if entry.name not in allowed_docs:
                errors.append(f"unexpected entry in docs/: {entry.name}")

    workflows_dir = repo_root / ".github" / "workflows"
    if workflows_dir.is_dir():
        workflow_names = sorted(p.name for p in workflows_dir.iterdir())
        if workflow_names != ["ci.yml"]:
            errors.append(
                ".github/workflows must contain only ci.yml (found: "
                + (", ".join(workflow_names) or "nothing")
                + ")"
            )

    if manifest is None:
        return errors, warnings

    skills_dir = repo_root / SKILLS_DIRNAME
    if not skills_dir.is_dir():
        errors.append(f"{SKILLS_DIRNAME}/ directory is missing")
        return errors, warnings

    manifest_ids = [source["id"] for source in manifest["sources"]]
    top_entries = sorted(p.name for p in skills_dir.iterdir())
    unexpected = sorted(set(top_entries) - set(manifest_ids))
    missing = sorted(set(manifest_ids) - set(top_entries))
    if unexpected:
        errors.append(f"unexpected entries in {SKILLS_DIRNAME}/: {', '.join(unexpected[:10])}")
    if missing:
        errors.append(f"missing source folders in {SKILLS_DIRNAME}/: {', '.join(missing)}")

    scans: dict[str, SourceScan] = {}
    for source in manifest["sources"]:
        source_root = skills_dir / source["id"]
        if source_root.is_symlink():
            errors.append(f"{SKILLS_DIRNAME}/{source['id']}: symlinks are not allowed")
            continue
        if not source_root.is_dir():
            continue
        scan = scan_source_dir(
            source_root,
            source["id"],
            errors,
            warnings,
            allow_mismatched_names=bool(source.get("allow_mismatched_names", False)),
            allow_nested_skills=bool(source.get("allow_nested_skills", False)),
        )
        scans[source["id"]] = scan
        check_license_coverage(source, source_root, scan, repo_root, errors)

    expected_entries = build_expected_skill_entries(manifest["sources"], scans)
    entries_by_name: dict[str, list[dict[str, Any]]] = {}
    for entry in expected_entries:
        entries_by_name.setdefault(str(entry["name"]), []).append(entry)
    for name in sorted(entries_by_name):
        entries = entries_by_name[name]
        if len(entries) <= 1:
            continue
        preferred = next(
            (entry["id"] for entry in entries if entry.get("duplicate_of") is None),
            entries[0]["id"],
        )
        ids = ", ".join(str(entry["id"]) for entry in entries)
        warnings.append(
            f"skill name '{name}' appears in multiple skills: {ids} (preferred copy: {preferred})"
        )

    catalog, catalog_errors = read_catalog(repo_root)
    errors.extend(catalog_errors)
    renderable = False
    if catalog is not None:
        catalog_path = repo_root / CATALOG_FILE
        try:
            catalog_text = catalog_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{CATALOG_FILE}: cannot read file: {exc}")
            catalog_text = ""
        renderable = _check_catalog(manifest, scans, catalog, catalog_text, errors)
        readme_path = repo_root / README_FILE
        if readme_path.is_file():
            readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
            block, marker_error = extract_catalog_block(readme_text)
            if marker_error:
                errors.append(f"{README_FILE}: {marker_error}")
            elif renderable:
                expected_block = render_catalog_block(catalog)
                if block.strip() != expected_block.strip():
                    errors.append(
                        f"{README_FILE}: catalog block is out of date; run: "
                        "python scripts/skills_sync.py sync"
                    )

    notices_path = repo_root / NOTICES_FILE
    if notices_path.is_file():
        notices_text = notices_path.read_text(encoding="utf-8", errors="replace")
        notices_lower = notices_text.lower()
        noassertion_sources: list[str] = []
        for source in manifest["sources"]:
            url = f"https://github.com/{source['repo']}"
            if url not in notices_text:
                errors.append(f"{NOTICES_FILE}: missing attribution entry for {url}")
                continue
            if source.get("license") == NOASSERTION_LICENSE:
                noassertion_sources.append(url)
                context = " ".join(
                    line for line in notices_text.splitlines() if url in line
                ).lower()
                if "no license" not in context:
                    errors.append(
                        f"{NOTICES_FILE}: NOASSERTION source {url} must state that "
                        "upstream declares no license"
                    )
        if noassertion_sources:
            for marker in ("copyright", "request"):
                if marker not in notices_lower:
                    errors.append(
                        f"{NOTICES_FILE}: NOASSERTION sources require a notice mentioning "
                        f"'{marker}'"
                    )

    expected_audit: dict[str, Any] | None = None
    if catalog is not None:
        updated_at = catalog.get("updated_at")
        if isinstance(updated_at, str) and TIMESTAMP_PATTERN.fullmatch(updated_at):
            roots: dict[str, Path | None] = {}
            for source in manifest["sources"]:
                root = skills_dir / source["id"]
                if root.is_dir() and not root.is_symlink():
                    roots[source["id"]] = root
                else:
                    roots[source["id"]] = None
            expected_audit = build_audit(manifest["sources"], roots, updated_at)
        audit, audit_text, audit_errors = read_audit(repo_root)
        errors.extend(audit_errors)
        if audit is not None:
            _check_audit_file(audit, audit_text, expected_audit, errors)
        if renderable and expected_audit is not None:
            site_path = repo_root / SITE_FILE
            if site_path.is_file():
                try:
                    site_text = site_path.read_text(encoding="utf-8")
                except (OSError, UnicodeDecodeError) as exc:
                    errors.append(f"{SITE_FILE}: cannot read file: {exc}")
                else:
                    try:
                        expected_site = render_site(catalog, expected_audit)
                    except (KeyError, TypeError, ValueError, SyncError):
                        errors.append(
                            f"{SITE_FILE}: cannot render the site from catalog.json and audit.json"
                        )
                    else:
                        if site_text != expected_site:
                            errors.append(
                                f"{SITE_FILE}: file is out of date; run: "
                                "python scripts/skills_sync.py sync"
                            )

    return errors, warnings


# ---------------------------------------------------------------------------
# Upstream fetch and staging
# ---------------------------------------------------------------------------


def default_clone_url(repo: str) -> str:
    return f"https://github.com/{repo}.git"


def _run_git(
    args: list[str], *, timeout: int = GIT_TIMEOUT_SECONDS
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env.setdefault("LC_ALL", "C.UTF-8")
    try:
        return subprocess.run(
            ["git", *args],
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError as exc:
        raise SyncError(
            "git executable not found; install Git to sync upstream repositories"
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise SyncError(f"git {args[0]} timed out after {timeout}s") from exc


def sparse_paths_for(source: dict[str, Any]) -> list[str]:
    paths: list[str] = []
    for mount in source["mounts"]:
        src = str(mount["src"])
        if mount["mode"] == "file":
            parent = str(PurePosixPath(src).parent)
            candidate = parent if parent not in ("", ".") else None
        else:
            candidate = src
        if candidate and candidate not in paths:
            paths.append(candidate)
    return paths


def _git_error(action: str, repo_url: str, result: subprocess.CompletedProcess[str]) -> SyncError:
    detail = (result.stderr or result.stdout or "").strip().splitlines()
    tail = " | ".join(detail[-3:]) if detail else f"exit code {result.returncode}"
    return SyncError(f"{action} failed for {repo_url}: {tail}")


def _copy_tree(src: Path, dst: Path, exclude_rel: list[str], base: Path | None = None) -> None:
    base = base or src
    dst.mkdir(parents=True, exist_ok=True)
    for entry in sorted(src.iterdir(), key=lambda p: p.name):
        rel = entry.relative_to(base).as_posix()
        if any(rel == item or rel.startswith(item + "/") for item in exclude_rel):
            continue
        if entry.is_symlink():
            raise SyncError(f"unsupported symlink in upstream content: {rel}")
        if entry.is_dir():
            if entry.name in SKIP_COPY_DIRS:
                continue
            _copy_tree(entry, dst / entry.name, exclude_rel, base)
        elif entry.is_file():
            if entry.suffix.lower() in SKIP_COPY_SUFFIXES:
                continue
            target = dst / entry.name
            if target.exists():
                raise SyncError(f"duplicate output path while copying upstream content: {rel}")
            target.write_bytes(normalize_bytes(entry.read_bytes()))
        else:
            raise SyncError(f"unsupported file type in upstream content: {rel}")


def copy_mounts(checkout: Path, source: dict[str, Any], stage_dir: Path) -> list[str]:
    """Copy the configured mounts from a checkout into a staging directory."""
    notes: list[str] = []
    for mount in source["mounts"]:
        src = checkout.joinpath(*PurePosixPath(mount["src"]).parts)
        mode = mount["mode"]
        dest = mount["dest"]
        target = stage_dir.joinpath(*PurePosixPath(dest).parts) if dest else stage_dir
        if not src.exists():
            raise SyncError(f"path not found in upstream checkout: {mount['src']}")
        if src.is_symlink():
            raise SyncError(f"unsupported symlink in upstream content: {mount['src']}")
        if mode == "file":
            if not src.is_file():
                raise SyncError(f"expected a regular file upstream: {mount['src']}")
            if target.exists():
                raise SyncError(f"duplicate output path from mount: {mount['dest']}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(normalize_bytes(src.read_bytes()))
        elif mode == "children":
            if not src.is_dir():
                raise SyncError(f"expected a directory upstream: {mount['src']}")
            exclude = [str(item) for item in mount.get("exclude", [])]
            available = {child.name for child in src.iterdir() if child.is_dir()}
            for name in exclude:
                if name not in available:
                    notes.append(
                        f"exclude entry '{name}' was not found upstream in '{mount['src']}' "
                        f"for source '{source['id']}'"
                    )
            copied = 0
            for child in sorted(src.iterdir(), key=lambda p: p.name):
                if child.name in exclude:
                    continue
                if child.is_symlink():
                    raise SyncError(
                        f"unsupported symlink in upstream content: {mount['src']}/{child.name}"
                    )
                if child.is_dir():
                    _copy_tree(child, target / child.name, [])
                    copied += 1
            if copied == 0:
                raise SyncError(f"no directories copied from upstream path: {mount['src']}")
        elif mode == "tree":
            if not src.is_dir():
                raise SyncError(f"expected a directory upstream: {mount['src']}")
            _copy_tree(src, target, [str(item) for item in mount.get("exclude", [])])
        else:  # pragma: no cover - guarded by manifest validation
            raise SyncError(f"unknown mount mode: {mode}")
    return notes


@dataclass
class FetchResult:
    source_id: str
    commit: str
    stage_dir: Path
    notes: list[str] = field(default_factory=list)


def fetch_source(
    source: dict[str, Any],
    work_root: Path,
    clone_url_fn: CloneUrlFn,
) -> FetchResult:
    """Clone one upstream repository sparsely and stage its configured mounts."""
    source_id = source["id"]
    repo_url = clone_url_fn(source["repo"])
    checkout = work_root / "repos" / source_id
    stage_dir = work_root / "stage" / source_id

    clone = _run_git(
        [
            "clone",
            "--quiet",
            "--depth",
            "1",
            "--filter=blob:none",
            "--sparse",
            "--single-branch",
            "--branch",
            source["ref"],
            "--",
            repo_url,
            str(checkout),
        ]
    )
    if clone.returncode != 0:
        raise _git_error(f"git clone ({source['repo']}@{source['ref']})", repo_url, clone)

    sparse_paths = sparse_paths_for(source)
    if sparse_paths:
        sparse = _run_git(["-C", str(checkout), "sparse-checkout", "set", "--cone", *sparse_paths])
        if sparse.returncode != 0:
            raise _git_error(f"git sparse-checkout ({source['repo']})", repo_url, sparse)

    head = _run_git(["-C", str(checkout), "rev-parse", "HEAD"])
    if head.returncode != 0:
        raise _git_error(f"git rev-parse ({source['repo']})", repo_url, head)
    commit = head.stdout.strip()
    if not COMMIT_PATTERN.fullmatch(commit):
        raise SyncError(f"unexpected commit id from {source['repo']}: {commit!r}")

    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True)
    notes = copy_mounts(checkout, source, stage_dir)
    return FetchResult(source_id=source_id, commit=commit, stage_dir=stage_dir, notes=notes)


def fetch_all(
    sources: list[dict[str, Any]],
    work_root: Path,
    jobs: int,
    clone_url_fn: CloneUrlFn,
) -> dict[str, FetchResult]:
    results: dict[str, FetchResult] = {}
    failures: list[str] = []

    def record_failure(source: dict[str, Any], exc: Exception) -> None:
        failures.append(f"{source['id']} ({source['repo']}): {exc}")

    if jobs <= 1 or len(sources) == 1:
        for source in sources:
            try:
                results[source["id"]] = fetch_source(source, work_root, clone_url_fn)
            except SyncError as exc:
                record_failure(source, exc)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(jobs, len(sources))) as pool:
            future_map = {
                pool.submit(fetch_source, source, work_root, clone_url_fn): source
                for source in sources
            }
            for future in concurrent.futures.as_completed(future_map):
                source = future_map[future]
                try:
                    results[source["id"]] = future.result()
                except SyncError as exc:
                    record_failure(source, exc)
                except Exception as exc:  # noqa: BLE001 - report every upstream failure uniformly
                    record_failure(source, SyncError(f"unexpected error: {exc!r}"))

    if failures:
        raise SyncError(
            "failed to prepare upstream sources; no repository files were changed:\n"
            + "\n".join(f"- {failure}" for failure in sorted(failures))
        )
    return results


# ---------------------------------------------------------------------------
# Sync command
# ---------------------------------------------------------------------------


@dataclass
class SyncReport:
    source_count: int
    skill_count: int
    changed_sources: list[str]
    removed_sources: list[str]
    catalog_changed: bool
    readme_changed: bool
    summary: str
    notes: list[str]
    audit_changed: bool = False
    site_changed: bool = False

    @property
    def no_changes(self) -> bool:
        return not (
            self.changed_sources
            or self.removed_sources
            or self.catalog_changed
            or self.readme_changed
            or self.audit_changed
            or self.site_changed
        )


def _count_label(count: Any, noun: str) -> str:
    try:
        value = int(count)
    except (TypeError, ValueError):
        return f"{count} {noun}s"
    return f"{value} {noun}" if value == 1 else f"{value} {noun}s"


def _describe_sync(
    manifest: dict[str, Any],
    old_entries: dict[str, dict[str, Any]],
    new_entries: list[dict[str, Any]],
    catalog: dict[str, Any],
    disk_repaired: set[str] | None = None,
) -> str:
    repaired = disk_repaired or set()
    lines: list[str] = []
    for entry in new_entries:
        source_id = entry["id"]
        old = old_entries.get(source_id)
        skill_label = _count_label(entry["skill_count"], "skill")
        if old == entry:
            if source_id in repaired:
                lines.append(
                    f"- {entry['repo']}: restored vendored files to match upstream at "
                    f"{short_commit(entry['commit'])} ({skill_label})"
                )
            continue
        if old is None:
            lines.append(
                f"- added {entry['repo']} at {short_commit(entry['commit'])} ({skill_label})"
            )
            continue
        old_commit = str(old.get("commit", ""))
        new_commit = str(entry["commit"])
        old_count = old.get("skill_count")
        count_note = (
            f", skills {old_count} -> {entry['skill_count']}"
            if old_count != entry["skill_count"]
            else ""
        )
        if old.get("digest") != entry["digest"]:
            if old_commit != new_commit:
                lines.append(
                    f"- {entry['repo']}: {short_commit(old_commit)} -> {short_commit(new_commit)} "
                    f"({skill_label}{count_note})"
                )
            else:
                lines.append(
                    f"- {entry['repo']}: content refreshed at {short_commit(new_commit)} "
                    f"({skill_label}{count_note})"
                )
        elif old_commit != new_commit:
            lines.append(
                f"- {entry['repo']}: commit {short_commit(old_commit)} -> {short_commit(new_commit)}"
            )
        else:
            lines.append(f"- {entry['repo']}: metadata updated")
    manifest_ids = {source["id"] for source in manifest["sources"]}
    for source_id, old in old_entries.items():
        if source_id not in manifest_ids:
            lines.append(f"- removed {old.get('repo', source_id)}")
    if not lines:
        return "No upstream changes.\n"
    header = (
        f"Synced {_count_label(len(lines), 'source change')} across "
        f"{_count_label(catalog['source_count'], 'source')} "
        f"({_count_label(catalog['skill_count'], 'skill')})."
    )
    return header + "\n\n" + "\n".join(lines) + "\n"


def _disk_matches_scan(repo_root: Path, source: dict[str, Any], scan: SourceScan) -> bool:
    """Return True when the working tree copy already matches the staged scan."""
    source_id = source["id"]
    disk_root = repo_root / SKILLS_DIRNAME / source_id
    if not disk_root.is_dir() or disk_root.is_symlink():
        return False
    disk_errors: list[str] = []
    disk_warnings: list[str] = []
    disk_scan = scan_source_dir(
        disk_root,
        source_id,
        disk_errors,
        disk_warnings,
        allow_mismatched_names=bool(source.get("allow_mismatched_names", False)),
        allow_nested_skills=bool(source.get("allow_nested_skills", False)),
    )
    return (
        not disk_errors
        and disk_scan.digest == scan.digest
        and disk_scan.file_count == scan.file_count
    )


def _valid_previous_skill_entries(entries: Any) -> bool:
    return isinstance(entries, list) and all(
        isinstance(entry, dict) and set(entry) == set(SKILL_ENTRY_KEYS) for entry in entries
    )


def _decode_optional(data: bytes | None) -> str | None:
    if data is None:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def _refresh_previous_source_entry(
    source: dict[str, Any], previous: dict[str, Any]
) -> dict[str, Any]:
    """Update manifest-derived fields on an unselected source entry."""
    return {
        "id": source["id"],
        "name": source["name"],
        "repo": source["repo"],
        "url": f"https://github.com/{source['repo']}",
        "ref": source["ref"],
        "category": source["category"],
        "license": source["license"],
        "summary": source["summary"],
        "tags": list(source["tags"]),
        "preferred": bool(source.get("preferred", False)),
        "path": f"{SKILLS_DIRNAME}/{source['id']}",
        "commit": previous["commit"],
        "synced_at": previous["synced_at"],
        "skill_count": previous["skill_count"],
        "file_count": previous["file_count"],
        "bytes": previous["bytes"],
        "digest": previous["digest"],
    }


def _refresh_previous_skill_entry(entry: dict[str, Any]) -> dict[str, Any]:
    return {key: entry[key] for key in SKILL_ENTRY_KEYS}


def _valid_previous_entry(entry: Any) -> bool:
    if not isinstance(entry, dict) or set(entry) != set(SOURCE_ENTRY_KEYS):
        return False
    commit = entry.get("commit")
    synced_at = entry.get("synced_at")
    return (
        isinstance(commit, str)
        and bool(COMMIT_PATTERN.fullmatch(commit))
        and isinstance(synced_at, str)
        and bool(TIMESTAMP_PATTERN.fullmatch(synced_at))
    )


def sync_collection(
    repo_root: Path,
    *,
    only: list[str] | None = None,
    jobs: int = 4,
    clone_url_fn: CloneUrlFn = default_clone_url,
    now: str | None = None,
    summary_file: Path | None = None,
    keep_work: bool = False,
) -> SyncReport:
    """Refresh vendored skills, catalog.json, README.md, audit.json and the static site."""
    manifest, manifest_errors = read_manifest(repo_root)
    if manifest is None:
        raise SyncError("invalid sources.json:\n" + "\n".join(f"- {e}" for e in manifest_errors))

    sources: list[dict[str, Any]] = manifest["sources"]
    manifest_ids = [source["id"] for source in sources]
    manifest_by_id = {source["id"]: source for source in sources}
    if only:
        unknown = sorted(set(only) - set(manifest_ids))
        if unknown:
            raise SyncError(f"unknown source id(s) for --only: {', '.join(unknown)}")
        selected = [source for source in sources if source["id"] in set(only)]
    else:
        selected = list(sources)
    selected_ids = {source["id"] for source in selected}

    timestamp = now or utc_now()
    if not TIMESTAMP_PATTERN.fullmatch(timestamp):
        raise SyncError("--now must use the YYYY-MM-DDTHH:MM:SSZ format")

    old_catalog, _ = read_catalog(repo_root)
    old_entries: dict[str, dict[str, Any]] = {}
    old_skills_by_source: dict[str, list[dict[str, Any]]] = {}
    if old_catalog is not None and isinstance(old_catalog.get("sources"), list):
        for entry in old_catalog["sources"]:
            if isinstance(entry, dict) and isinstance(entry.get("id"), str):
                old_entries[entry["id"]] = entry
    if old_catalog is not None and isinstance(old_catalog.get("skills"), list):
        for entry in old_catalog["skills"]:
            if isinstance(entry, dict) and isinstance(entry.get("source"), str):
                old_skills_by_source.setdefault(entry["source"], []).append(entry)

    catalog_path = repo_root / CATALOG_FILE
    readme_path = repo_root / README_FILE
    audit_path = repo_root / AUDIT_FILE
    site_path = repo_root / SITE_FILE
    old_catalog_bytes = catalog_path.read_bytes() if catalog_path.is_file() else None
    if not readme_path.is_file():
        raise SyncError(f"{README_FILE} is missing; it must contain the catalog markers")
    old_readme_bytes = readme_path.read_bytes()
    try:
        old_readme_text = old_readme_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SyncError(f"{README_FILE} is not valid UTF-8: {exc}") from exc
    _, marker_error = extract_catalog_block(old_readme_text)
    if marker_error:
        raise SyncError(f"{README_FILE}: {marker_error}")
    old_audit_bytes = audit_path.read_bytes() if audit_path.is_file() else None
    old_site_bytes = site_path.read_bytes() if site_path.is_file() else None

    work_root = Path(tempfile.mkdtemp(prefix="skills-sync-"))
    print(f"Preparing {len(selected)} source(s) in {work_root}")
    try:
        fetched = fetch_all(selected, work_root, max(1, jobs), clone_url_fn)

        scans: dict[str, SourceScan] = {}
        scan_errors: list[str] = []
        scan_warnings: list[str] = []
        for source in selected:
            stage_root = fetched[source["id"]].stage_dir
            scans[source["id"]] = scan_source_dir(
                stage_root,
                source["id"],
                scan_errors,
                scan_warnings,
                allow_mismatched_names=bool(source.get("allow_mismatched_names", False)),
                allow_nested_skills=bool(source.get("allow_nested_skills", False)),
            )
        if scan_errors:
            raise SyncError(
                "upstream content failed validation; no repository files were changed:\n"
                + "\n".join(f"- {error}" for error in scan_errors[:25])
            )

        source_entries: list[dict[str, Any]] = []
        entries_by_source: dict[str, list[dict[str, Any]]] = {}
        for source in sources:
            source_id = source["id"]
            if source_id in selected_ids:
                scan = scans[source_id]
                fetch = fetched[source_id]
                previous = old_entries.get(source_id)
                reuse = (
                    _valid_previous_entry(previous)
                    and previous is not None
                    and previous.get("digest") == scan.digest
                )
                if reuse and previous is not None:
                    commit = previous["commit"]
                    synced_at = previous["synced_at"]
                else:
                    commit = fetch.commit
                    synced_at = timestamp
                source_entries.append(make_source_entry(source, scan, commit, synced_at))
                entries_by_source[source_id] = make_skill_entries(source_id, scan, source["tags"])
            else:
                previous = old_entries.get(source_id)
                if not _valid_previous_entry(previous):
                    raise SyncError(
                        f"source '{source_id}' has no valid catalog entry; run a full sync without --only"
                    )
                assert previous is not None
                previous_skills = old_skills_by_source.get(source_id, [])
                if not _valid_previous_skill_entries(previous_skills) or len(
                    previous_skills
                ) != int(previous.get("skill_count", -1)):
                    raise SyncError(
                        f"source '{source_id}' has invalid catalog skill entries; run a full sync without --only"
                    )
                source_entries.append(_refresh_previous_source_entry(source, previous))
                entries_by_source[source_id] = [
                    _refresh_previous_skill_entry(entry) for entry in previous_skills
                ]

        apply_skill_metadata(sources, entries_by_source)
        skill_entries = [
            entry for source in sources for entry in entries_by_source.get(source["id"], [])
        ]

        updated_at = max(entry["synced_at"] for entry in source_entries)
        catalog = assemble_catalog(source_entries, skill_entries, updated_at)
        catalog_text = dump_catalog(catalog)
        catalog_changed = _decode_optional(old_catalog_bytes) != catalog_text

        new_block = render_catalog_block(catalog)
        existing_block, _ = extract_catalog_block(old_readme_text)
        if existing_block.strip() == new_block.strip():
            new_readme_text = old_readme_text
        else:
            new_readme_text = replace_catalog_block(old_readme_text, new_block)
        readme_changed = new_readme_text != old_readme_text

        audit_roots: dict[str, Path | None] = {}
        for source in sources:
            source_id = source["id"]
            if source_id in selected_ids:
                audit_roots[source_id] = fetched[source_id].stage_dir
            else:
                disk_root = repo_root / SKILLS_DIRNAME / source_id
                audit_roots[source_id] = (
                    disk_root if disk_root.is_dir() and not disk_root.is_symlink() else None
                )
        audit = build_audit(sources, audit_roots, updated_at)
        audit_text = dump_audit(audit)
        audit_changed = _decode_optional(old_audit_bytes) != audit_text
        site_text = render_site(catalog, audit)
        site_changed = _decode_optional(old_site_bytes) != site_text

        new_entries_by_id = {entry["id"]: entry for entry in source_entries}
        disk_mismatch = {
            source_id
            for source_id in selected_ids
            if not _disk_matches_scan(repo_root, manifest_by_id[source_id], scans[source_id])
        }
        changed_ids = [
            source_id
            for source_id in manifest_ids
            if source_id in selected_ids
            and (
                old_entries.get(source_id) != new_entries_by_id[source_id]
                or source_id in disk_mismatch
            )
        ]
        removed_ids = [source_id for source_id in old_entries if source_id not in manifest_ids]

        summary = _describe_sync(
            manifest,
            old_entries,
            source_entries,
            catalog,
            disk_repaired=disk_mismatch & set(changed_ids),
        )
        notes: list[str] = sorted(scan_warnings)
        for source in selected:
            notes.extend(fetched[source["id"]].notes)

        skills_dir = repo_root / SKILLS_DIRNAME
        skills_dir.mkdir(exist_ok=True)
        manifest_id_set = set(manifest_ids)
        stale_entries = sorted(
            p.name for p in skills_dir.iterdir() if p.name not in manifest_id_set
        )

        report = SyncReport(
            source_count=len(source_entries),
            skill_count=len(skill_entries),
            changed_sources=changed_ids,
            removed_sources=removed_ids,
            catalog_changed=catalog_changed,
            readme_changed=readme_changed,
            summary=summary,
            notes=notes,
            audit_changed=audit_changed,
            site_changed=site_changed,
        )

        if report.no_changes and not stale_entries:
            if summary_file is not None:
                atomic_write_text(summary_file, summary)
            print(summary.rstrip())
            return report

        _apply_sync(
            repo_root=repo_root,
            work_root=work_root,
            changed_ids=changed_ids,
            stale_entries=stale_entries,
            catalog_text=catalog_text if catalog_changed else None,
            readme_text=new_readme_text if readme_changed else None,
            audit_text=audit_text if audit_changed else None,
            site_text=site_text if site_changed else None,
            old_catalog_bytes=old_catalog_bytes,
            old_readme_bytes=old_readme_bytes,
            old_audit_bytes=old_audit_bytes,
            old_site_bytes=old_site_bytes,
        )

        for note in notes:
            print(f"warning: {note}", file=sys.stderr)
        for source in selected:
            scan = scans[source["id"]]
            mark = "*" if source["id"] in changed_ids else "="
            print(
                f"{mark} {source['id']}: {source['repo']}@{short_commit(new_entries_by_id[source['id']]['commit'])} "
                f"- {len(scan.skills)} skills, {human_size(scan.bytes)}"
            )
        if summary_file is not None:
            atomic_write_text(summary_file, summary)
        print(summary.rstrip())
        return report
    finally:
        if keep_work:
            print(f"Kept work directory: {work_root}")
        else:
            shutil.rmtree(work_root, ignore_errors=True)


def _apply_sync(
    *,
    repo_root: Path,
    work_root: Path,
    changed_ids: list[str],
    stale_entries: list[str],
    catalog_text: str | None,
    readme_text: str | None,
    audit_text: str | None,
    site_text: str | None,
    old_catalog_bytes: bytes | None,
    old_readme_bytes: bytes | None,
    old_audit_bytes: bytes | None,
    old_site_bytes: bytes | None,
) -> None:
    """Swap staged sources into place, then validate; roll back on any failure."""
    skills_dir = repo_root / SKILLS_DIRNAME
    backup_dir = Path(tempfile.mkdtemp(prefix=".sync-backup-", dir=repo_root))
    applied_new: list[Path] = []
    moved_old: list[tuple[Path, Path]] = []
    catalog_path = repo_root / CATALOG_FILE
    readme_path = repo_root / README_FILE
    audit_path = repo_root / AUDIT_FILE
    site_path = repo_root / SITE_FILE
    site_dir = repo_root / SITE_DIR
    site_dir_existed = site_dir.is_dir()
    try:
        for name in [*changed_ids, *stale_entries]:
            dest = skills_dir / name
            if dest.exists() or dest.is_symlink():
                backup = backup_dir / name
                os.replace(dest, backup)
                moved_old.append((dest, backup))
        for source_id in changed_ids:
            dest = skills_dir / source_id
            applied_new.append(dest)
            shutil.copytree(work_root / "stage" / source_id, dest, symlinks=False)
        if catalog_text is not None:
            atomic_write_text(catalog_path, catalog_text)
        if readme_text is not None:
            atomic_write_text(readme_path, readme_text)
        if audit_text is not None:
            atomic_write_text(audit_path, audit_text)
        if site_text is not None:
            atomic_write_text(site_path, site_text)

        errors, warnings = run_checks(repo_root)
        for warning in warnings:
            print(f"warning: {warning}", file=sys.stderr)
        if errors:
            preview = "\n".join(f"- {error}" for error in errors[:25])
            more = f"\n- ... and {len(errors) - 25} more" if len(errors) > 25 else ""
            raise SyncError(
                f"validation after sync failed ({len(errors)} error(s)); changes were rolled back:\n"
                + preview
                + more
            )
    except BaseException:
        for dest in applied_new:
            remove_path(dest)
        for dest, backup in reversed(moved_old):
            if backup.exists() or backup.is_symlink():
                if dest.exists() or dest.is_symlink():
                    remove_path(dest)
                os.replace(backup, dest)
        restore_bytes(catalog_path, old_catalog_bytes)
        restore_bytes(readme_path, old_readme_bytes)
        restore_bytes(audit_path, old_audit_bytes)
        restore_bytes(site_path, old_site_bytes)
        if not site_dir_existed and site_dir.exists():
            shutil.rmtree(site_dir, ignore_errors=True)
        raise
    finally:
        shutil.rmtree(backup_dir, ignore_errors=True)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def default_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skills_sync.py",
        description="Synchronise and validate the curated skills collection.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    sync_parser = subparsers.add_parser(
        "sync",
        help=(
            "fetch upstream repositories and refresh skills/, catalog.json, README.md, "
            "audit.json and site/index.html"
        ),
    )
    sync_parser.add_argument(
        "--only",
        action="append",
        metavar="SOURCE",
        help=(
            "sync only this source id (repeatable); other sources keep their vendored files "
            "and refresh catalog metadata"
        ),
    )
    sync_parser.add_argument(
        "--jobs",
        type=int,
        default=4,
        help="number of upstream repositories to fetch in parallel (default: 4)",
    )
    sync_parser.add_argument(
        "--summary-file",
        type=Path,
        help="write a short plain-text summary of the sync to this file",
    )
    sync_parser.add_argument(
        "--keep-work",
        action="store_true",
        help="keep the temporary work directory for inspection",
    )
    sync_parser.add_argument(
        "--repo-root",
        type=Path,
        help="repository root to operate on (default: parent of scripts/)",
    )
    sync_parser.add_argument(
        "--now",
        help="override the sync timestamp (YYYY-MM-DDTHH:MM:SSZ); intended for tests",
    )

    check_parser = subparsers.add_parser(
        "check",
        help="validate the manifest, vendored files, catalog, README, audit and site offline",
    )
    check_parser.add_argument(
        "--repo-root",
        type=Path,
        help="repository root to validate (default: parent of scripts/)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    repo_root = (args.repo_root or default_repo_root()).resolve()

    if args.command == "sync":
        try:
            sync_collection(
                repo_root,
                only=args.only,
                jobs=args.jobs,
                now=args.now,
                summary_file=args.summary_file,
                keep_work=args.keep_work,
            )
        except SyncError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        return 0

    if args.command == "check":
        errors, warnings = run_checks(repo_root)
        for warning in warnings:
            print(f"warning: {warning}", file=sys.stderr)
        if errors:
            for error in errors:
                print(f"error: {error}", file=sys.stderr)
            print(f"Collection check failed with {len(errors)} error(s).", file=sys.stderr)
            return 1
        manifest, _ = read_manifest(repo_root)
        catalog, _ = read_catalog(repo_root)
        assert manifest is not None and catalog is not None
        print(
            f"Collection OK: {catalog['source_count']} sources, {catalog['skill_count']} skills, "
            f"{catalog['total_files']:,} files, {human_size(catalog['total_bytes'])}."
        )
        return 0

    print(f"error: unknown command {args.command!r}", file=sys.stderr)  # pragma: no cover
    return 2


if __name__ == "__main__":
    sys.exit(main())

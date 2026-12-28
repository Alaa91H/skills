"""Offline tests for scripts/skills_sync.py.

Each test builds throwaway local git repositories to stand in for upstream
sources, so the suite never touches the network.
"""

from __future__ import annotations

import copy
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest
import skills_sync as ss

REPO_ROOT = Path(__file__).resolve().parent.parent
T1 = "2026-01-10T03:17:00Z"
T2 = "2026-01-11T03:17:00Z"
T3 = "2026-01-12T03:17:00Z"
T4 = "2026-01-13T03:17:00Z"

MIT_TEXT = (
    "MIT License\n\n"
    "Copyright (c) 2026 Example Contributors\n\n"
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    'of this software and associated documentation files (the "Software"), to deal\n'
    "in the Software without restriction.\n"
)
APACHE_TEXT = "Apache License\nVersion 2.0, January 2004\nhttp://www.apache.org/licenses/\n"
DIGEST_PATTERN = re.compile(r"^sha256:[0-9a-f]{64}$")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def git(repo: Path, *args: str) -> str:
    env = os.environ.copy()
    env.update(
        {
            "GIT_AUTHOR_NAME": "Upstream Author",
            "GIT_AUTHOR_EMAIL": "upstream@example.com",
            "GIT_COMMITTER_NAME": "Upstream Author",
            "GIT_COMMITTER_EMAIL": "upstream@example.com",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
        }
    )
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert result.returncode == 0, f"git {' '.join(args)} failed: {result.stderr}"
    return result.stdout.strip()


def write_file(root: Path, rel: str, content: str | bytes) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
    return path


def make_repo(path: Path, files: dict[str, str | bytes], *, branch: str = "main") -> Path:
    path.mkdir(parents=True, exist_ok=True)
    git(path, "init", "-q", "-b", branch)
    for rel, content in files.items():
        write_file(path, rel, content)
    commit_all(path, "initial upstream state")
    return path


def commit_all(repo: Path, message: str = "upstream update") -> str:
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def skill_md(name: str, description: str = "A short description.", body: str = "# Notes\n") -> str:
    return f"---\nname: {name}\ndescription: {description}\n---\n\n{body}"


def snapshot(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def backup_dirs(root: Path) -> list[Path]:
    return sorted(root.glob(".sync-backup-*"))


def read_catalog(root: Path) -> dict[str, Any]:
    return json.loads((root / "catalog.json").read_text(encoding="utf-8"))


def write_manifest(root: Path, manifest: dict[str, Any]) -> None:
    write_file(root, "sources.json", json.dumps(manifest, indent=2) + "\n")


def make_manifest(*sources: dict[str, Any]) -> dict[str, Any]:
    return {"schema_version": 1, "sources": [copy.deepcopy(source) for source in sources]}


def alpha_source(**overrides: Any) -> dict[str, Any]:
    source: dict[str, Any] = {
        "id": "alpha",
        "name": "Alpha Skills",
        "repo": "owner/alpha",
        "ref": "main",
        "category": "Engineering",
        "license": "MIT",
        "summary": "Alpha <skills> & tools for testing.",
        "mounts": [
            {"src": "skills", "dest": "", "mode": "children", "exclude": ["skip"]},
            {"src": "LICENSE", "dest": "LICENSE", "mode": "file"},
        ],
    }
    source.update(overrides)
    return source


def beta_source() -> dict[str, Any]:
    return {
        "id": "beta",
        "name": "Beta Skills",
        "repo": "owner/beta",
        "ref": "main",
        "category": "Design",
        "license": "Apache-2.0",
        "summary": "Beta layout with mirrored folders.",
        "mounts": [
            {"src": "skills", "dest": "skills", "mode": "tree"},
            {"src": "agents", "dest": "agents", "mode": "tree"},
            {"src": "references", "dest": "references", "mode": "tree"},
            {"src": "docs/agents.md", "dest": "docs/agents.md", "mode": "file"},
            {"src": "LICENSE", "dest": "LICENSE", "mode": "file"},
        ],
    }


def gamma_source() -> dict[str, Any]:
    return {
        "id": "gamma",
        "name": "Gamma Skills",
        "repo": "owner/gamma",
        "ref": "main",
        "category": "Documents",
        "license": "MIT",
        "summary": "Gamma skills stored under a hidden upstream folder.",
        "mounts": [
            {"src": ".claude/skills", "dest": "", "mode": "children"},
            {"src": "LICENSE", "dest": "LICENSE", "mode": "file"},
        ],
    }


def alpha_files() -> dict[str, str | bytes]:
    return {
        "LICENSE": MIT_TEXT,
        "README.md": "# Alpha upstream\n",
        "skills/one/SKILL.md": skill_md("one", "First alpha skill."),
        "skills/one/references/guide.md": "# Guide\n\nAlpha details.\n",
        "skills/two/SKILL.md": skill_md("two", "Second alpha skill.")
        .replace("\n", "\r\n")
        .encode("utf-8"),
        "skills/two/data.bin": b"\x00\x01alpha\r\nbinary\r\npayload",
        "skills/skip/SKILL.md": skill_md("skip", "Excluded skill."),
    }


def beta_files() -> dict[str, str | bytes]:
    return {
        "LICENSE": APACHE_TEXT,
        "README.md": "# Beta upstream\n",
        "skills/beta-one/SKILL.md": skill_md("beta-one", "Beta skill."),
        "skills/beta-one/assets/note.txt": "asset\n",
        "agents/helper.md": "# Helper\n\nSee [agents doc](../docs/agents.md).\n",
        "references/ref.md": "# Reference\n",
        "docs/agents.md": "# Agents doc\n",
        "docs/unused.md": "not mounted\n",
        "tools/unused.sh": "echo unused\n",
    }


def gamma_files() -> dict[str, str | bytes]:
    return {
        "LICENSE": MIT_TEXT,
        "README.md": "# Gamma upstream\n",
        ".claude/skills/gamma-skill/SKILL.md": skill_md("gamma-skill", "Gamma skill."),
        ".claude/skills/gamma-skill/extra.txt": "extra\n",
    }


def write_collection_files(
    root: Path, manifest: dict[str, Any], *, notices: str | None = None
) -> None:
    root.mkdir(parents=True, exist_ok=True)
    write_manifest(root, manifest)
    write_file(
        root,
        "README.md",
        "# Test Collection\n\nIntro paragraph.\n\n"
        f"{ss.CATALOG_START}\n{ss.CATALOG_END}\n\nOutro paragraph.\n",
    )
    write_file(root, "LICENSE", MIT_TEXT)
    write_file(root, "CHANGELOG.md", "# Changelog\n")
    if notices is None:
        lines = ["# Third-Party Notices", ""]
        lines.extend(f"- https://github.com/{source['repo']}" for source in manifest["sources"])
        notices = "\n".join(lines) + "\n"
    write_file(root, "THIRD_PARTY_NOTICES.md", notices)
    for rel in (
        "docs/ARCHITECTURE.md",
        "docs/DECISIONS.md",
        "docs/PROJECT_STATUS.md",
        "docs/ROADMAP.md",
    ):
        write_file(root, rel, "# Doc\n")
    write_file(root, ".github/workflows/ci.yml", "name: CI\n")
    write_file(root, "scripts/skills_sync.py", "# stub\n")
    write_file(root, "scripts/release.py", "# stub\n")


def make_sandbox(
    tmp_path: Path,
    sources: list[dict[str, Any]],
    *,
    files: dict[str, dict[str, str | bytes]] | None = None,
) -> tuple[Path, dict[str, str], dict[str, Path]]:
    default_files: dict[str, dict[str, str | bytes]] = {
        "alpha": alpha_files(),
        "beta": beta_files(),
        "gamma": gamma_files(),
    }
    default_files.update(files or {})
    base = tmp_path / "upstreams"
    repos = {
        "alpha": make_repo(base / "alpha", default_files["alpha"]),
        "beta": make_repo(base / "beta", default_files["beta"]),
        "gamma": make_repo(base / "gamma", default_files["gamma"]),
    }
    urls = {
        "owner/alpha": repos["alpha"].as_uri(),
        "owner/beta": repos["beta"].as_uri(),
        "owner/gamma": repos["gamma"].as_uri(),
    }
    root = tmp_path / "collection"
    write_collection_files(root, make_manifest(*sources))
    return root, urls, repos


def source_entry(catalog: dict[str, Any], source_id: str) -> dict[str, Any]:
    return next(entry for entry in catalog["sources"] if entry["id"] == source_id)


def skill_entry(catalog: dict[str, Any], skill_id: str) -> dict[str, Any]:
    return next(entry for entry in catalog["skills"] if entry["id"] == skill_id)


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------


def test_repository_manifest_is_valid_and_ordered():
    manifest = json.loads((REPO_ROOT / "sources.json").read_text(encoding="utf-8"))
    assert ss.validate_manifest(manifest) == []
    assert [source["id"] for source in manifest["sources"]] == [
        "anthropics",
        "obra",
        "mattpocock",
        "addyosmani",
        "emilkowalski",
        "nextlevelbuilder",
        "coreyhaines31",
        "huggingface",
        "obsidianmd",
        "blader",
        "cloudflare-security",
        "cloudflare",
        "expo",
        "ponytail",
    ]
    repos = [source["repo"] for source in manifest["sources"]]
    assert len(set(repos)) == len(repos)


def test_manifest_root_errors():
    assert ss.validate_manifest([]) == ["sources.json: root must be a JSON object"]
    errors = ss.validate_manifest({"schema_version": 2, "sources": [], "extra": True})
    assert "sources.json: unexpected top-level keys: extra" in errors
    assert "sources.json: schema_version must be 1" in errors
    assert "sources.json: 'sources' must be a non-empty list" in errors
    errors = ss.validate_manifest(
        {"schema_version": 1, "sources": [alpha_source(), alpha_source()]}
    )
    assert any("duplicate source id 'alpha'" in error for error in errors)


def _manifest_errors_for(source: Any) -> list[str]:
    return ss.validate_manifest({"schema_version": 1, "sources": [source]})


def test_manifest_duplicate_ids_reported_once():
    other = copy.deepcopy(alpha_source())
    other["repo"] = "owner/other"
    errors = ss.validate_manifest({"schema_version": 1, "sources": [alpha_source(), other]})
    assert errors == ["sources.json: sources[1]: duplicate source id 'alpha'"]


@pytest.mark.parametrize(
    ("field", "value", "fragment"),
    [
        ("id", "Alpha", "id must match"),
        ("id", "alpha--one", "id must match"),
        ("id", "a" * 65, "id is longer than 64 characters"),
        ("name", "   ", "name must be a non-empty string"),
        ("name", "x" * 81, "name must be a non-empty string"),
        ("repo", "alpha", "repo must look like 'owner/name'"),
        ("repo", "owner/alpha/extra", "repo must look like 'owner/name'"),
        ("repo", "owner/alpha name", "repo must look like 'owner/name'"),
        ("ref", "--upload-pack=evil", "ref must be a plain branch name"),
        ("ref", "feature/../main", "ref must be a plain branch name"),
        ("ref", "/main", "ref must be a plain branch name"),
        ("ref", "main/", "ref must be a plain branch name"),
        ("ref", "main.lock", "ref must be a plain branch name"),
        ("ref", "main branch", "ref must be a plain branch name"),
        ("category", "", "category must be a non-empty string"),
        ("license", "MIT OR Apache-2.0", "license must be an SPDX identifier"),
        ("license", "", "license must be an SPDX identifier"),
        ("summary", "line\nbreak", "summary must be one line"),
        ("summary", "   ", "summary must be one line"),
        ("summary", "x" * 301, "summary must be one line"),
        ("mounts", [], "mounts must be a non-empty list"),
        ("mounts", {"src": "skills"}, "mounts must be a non-empty list"),
    ],
)
def test_manifest_source_field_errors(field: str, value: Any, fragment: str):
    source = alpha_source()
    source[field] = value
    errors = _manifest_errors_for(source)
    assert any(fragment in error for error in errors), errors


def test_manifest_source_key_errors():
    extra = alpha_source(extra="nope")
    assert _manifest_errors_for(extra) == ["sources.json: sources[0]: unexpected keys: extra"]
    missing = alpha_source()
    del missing["summary"]
    assert _manifest_errors_for(missing) == ["sources.json: sources[0]: missing keys: summary"]
    assert ss.validate_manifest({"schema_version": 1, "sources": ["alpha"]}) == [
        "sources.json: sources[0] must be an object"
    ]


@pytest.mark.parametrize(
    ("mounts", "fragment"),
    [
        (["skills"], "mounts[0] must be an object"),
        ([{"src": "skills", "dest": ""}], "mounts[0]: missing keys: mode"),
        ([{"dest": "", "mode": "children"}], "mounts[0]: missing keys: src"),
        (
            [{"src": "skills", "dest": "", "mode": "children", "extra": 1}],
            "mounts[0]: unexpected keys: extra",
        ),
        (
            [{"src": "../skills", "dest": "", "mode": "children"}],
            "mounts[0]: src must be a clean relative path",
        ),
        (
            [{"src": "skills/./one", "dest": "", "mode": "children"}],
            "mounts[0]: src must be a clean relative path",
        ),
        (
            [{"src": "skills", "dest": "../outside", "mode": "tree"}],
            "mounts[0]: dest must be a clean relative path",
        ),
        (
            [{"src": "skills", "dest": "/abs", "mode": "tree"}],
            "mounts[0]: dest must be a clean relative path",
        ),
        (
            [{"src": "skills", "dest": "skills\\one", "mode": "tree"}],
            "mounts[0]: dest must be a clean relative path",
        ),
        (
            [{"src": "skills", "dest": "", "mode": "copy"}],
            "mounts[0]: mode must be one of",
        ),
        (
            [{"src": "LICENSE", "dest": "", "mode": "file"}],
            "mounts[0]: file mounts need a non-empty relative dest",
        ),
        (
            [{"src": "LICENSE", "dest": "LICENSE", "mode": "file", "exclude": ["x"]}],
            "mounts[0]: exclude is not supported for file mounts",
        ),
        (
            [{"src": "skills", "dest": "", "mode": "children", "exclude": "../skip"}],
            "mounts[0]: exclude must be a list of clean relative paths",
        ),
        (
            [{"src": "skills", "dest": "", "mode": "children", "exclude": "skip"}],
            "mounts[0]: exclude must be a list of clean relative paths",
        ),
        (
            [
                {"src": "skills", "dest": "skills", "mode": "tree"},
                {"src": "agents", "dest": "skills", "mode": "tree"},
            ],
            "mounts[1]: duplicate dest 'skills'",
        ),
        (
            [
                {"src": "skills", "dest": "skills", "mode": "tree"},
                {"src": "agents", "dest": "skills/agents", "mode": "tree"},
            ],
            "mount destinations overlap: 'skills' and 'skills/agents'",
        ),
    ],
)
def test_manifest_mount_errors(mounts: list[Any], fragment: str):
    source = alpha_source(mounts=mounts)
    errors = _manifest_errors_for(source)
    assert any(fragment in error for error in errors), errors


def test_read_manifest_reports_missing_and_malformed_files(tmp_path):
    manifest, errors = ss.read_manifest(tmp_path)
    assert manifest is None
    assert errors == ["sources.json is missing"]
    write_file(tmp_path, "sources.json", "{not json")
    manifest, errors = ss.read_manifest(tmp_path)
    assert manifest is None
    assert len(errors) == 1
    assert errors[0].startswith("sources.json: cannot parse JSON")


# ---------------------------------------------------------------------------
# Front matter and scanning
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "text",
    [
        "---\nname: demo\ndescription: Does things.\n---\n\n# Demo\n",
        "---\r\nname: demo\r\ndescription: Does things.\r\n---\r\n\r\n# Demo\r\n",
        "---\nname: demo\ndescription: Does things.\n---",
        "--- \nname: demo\ndescription: Does things.\n--- \nRest\n",
    ],
)
def test_parse_frontmatter_accepts_valid_documents(text: str):
    data, error = ss.parse_frontmatter(text)
    assert error is None
    assert data == {"name": "demo", "description": "Does things."}


@pytest.mark.parametrize(
    ("text", "fragment"),
    [
        ("# No front matter\n", "missing or unterminated"),
        ("---\nname: demo\n", "missing or unterminated"),
        ("---\nname: [unclosed\n---\n", "invalid YAML front matter"),
        ("---\n- just\n- a list\n---\n", "front matter must be a YAML mapping"),
        ("---\njust a string\n---\n", "front matter must be a YAML mapping"),
    ],
)
def test_parse_frontmatter_rejects_invalid_documents(text: str, fragment: str):
    data, error = ss.parse_frontmatter(text)
    assert data is None
    assert error is not None
    assert fragment in error


def scan_dir(
    tmp_path: Path, files: dict[str, str | bytes]
) -> tuple[ss.SourceScan, list[str], list[str]]:
    root = tmp_path / "src"
    for rel, content in files.items():
        write_file(root, rel, content)
    errors: list[str] = []
    warnings: list[str] = []
    result = ss.scan_source_dir(root, "demo", errors, warnings)
    return result, errors, warnings


def test_scan_source_dir_collects_skills(tmp_path):
    files = {
        "README.md": "# Support file\n",
        "LICENSE": MIT_TEXT,
        "one/SKILL.md": skill_md("one", '"First    alpha   skill."'),
        "one/references/guide.md": "# Guide\n",
        "two/SKILL.md": skill_md("two", "Second skill."),
    }
    scan, errors, warnings = scan_dir(tmp_path, files)
    assert errors == []
    assert warnings == []
    assert [skill.name for skill in scan.skills] == ["one", "two"]
    assert [skill.path for skill in scan.skills] == ["skills/demo/one", "skills/demo/two"]
    assert scan.skills[0].description == "First alpha skill."
    assert scan.skills[0].file_count == 2
    assert scan.skills[1].file_count == 1
    assert scan.file_count == 5
    assert scan.bytes == sum(len(content.encode()) for content in files.values())
    assert DIGEST_PATTERN.fullmatch(scan.digest)
    assert all(DIGEST_PATTERN.fullmatch(skill.digest) for skill in scan.skills)

    again, errors, _ = scan_dir(tmp_path, files)
    assert errors == []
    assert again.digest == scan.digest
    assert again.skills == scan.skills


@pytest.mark.parametrize(
    ("content", "fragment"),
    [
        ("---\ndescription: Missing name.\n---\n", "front matter is missing 'name'"),
        ("---\nname: 123\ndescription: Numeric name.\n---\n", "front matter is missing 'name'"),
        ("---\nname: Demo\ndescription: Uppercase.\n---\n", "'name' must be lowercase"),
        ("---\nname: other\ndescription: Fine.\n---\n", "does not match folder 'demo'"),
        ("---\nname: demo\n---\n", "front matter is missing 'description'"),
        ("---\nname: demo\ndescription: '   '\n---\n", "front matter is missing 'description'"),
    ],
)
def test_scan_reports_frontmatter_errors(tmp_path: Path, content: str, fragment: str):
    _, errors, _ = scan_dir(tmp_path, {"demo/SKILL.md": content})
    assert any(fragment in error for error in errors), errors
    assert all(error.startswith("skills/demo/demo:") for error in errors)


def test_scan_description_limits(tmp_path: Path):
    advisory = "a" * 1025
    scan, errors, warnings = scan_dir(
        tmp_path / "advisory", {"demo/SKILL.md": skill_md("demo", advisory)}
    )
    assert errors == []
    assert warnings == ["skills/demo/demo: description is 1025 characters (advisory limit 1024)"]
    assert scan.skills[0].description == advisory

    _, errors, warnings = scan_dir(
        tmp_path / "boundary", {"demo/SKILL.md": skill_md("demo", "a" * 1024)}
    )
    assert errors == []
    assert warnings == []

    _, errors, _ = scan_dir(tmp_path / "hard", {"demo/SKILL.md": skill_md("demo", "a" * 2001)})
    assert errors == ["skills/demo/demo: description is 2001 characters (hard limit 2000)"]


def test_scan_collapses_whitespace_before_applying_limits(tmp_path: Path):
    description = " ".join(["word"] * 200)
    assert len(description) == 999
    padded = description.replace(" ", " " * 8)
    assert len(padded) > 2000
    scan, errors, warnings = scan_dir(tmp_path, {"demo/SKILL.md": skill_md("demo", padded)})
    assert errors == []
    assert warnings == []
    assert scan.skills[0].description == description


def test_scan_rejects_bad_skill_files(tmp_path: Path):
    _, errors, _ = scan_dir(
        tmp_path / "binary", {"demo/SKILL.md": b"---\nname: demo\ndescription: \xff\n---\n"}
    )
    assert len(errors) == 1
    assert "SKILL.md is not valid UTF-8" in errors[0]

    _, errors, _ = scan_dir(tmp_path / "empty", {"demo/SKILL.md": "   \n"})
    assert errors == ["skills/demo/demo: SKILL.md is empty"]


def test_scan_flags_disallowed_entries_and_nesting(tmp_path: Path):
    files = {
        "demo/SKILL.md": skill_md("demo"),
        "demo/AGENTS.md": "tool instructions\n",
        "demo/CLAUDE.md": "tool instructions\n",
        "demo/.DS_Store": "junk\n",
        "demo/.claude/settings.json": "{}\n",
        "demo/nested/SKILL.md": skill_md("nested"),
    }
    scan, errors, _ = scan_dir(tmp_path, files)
    assert "skills/demo/demo/AGENTS.md: disallowed file name 'AGENTS.md'" in errors
    assert "skills/demo/demo/CLAUDE.md: disallowed file name 'CLAUDE.md'" in errors
    assert "skills/demo/demo/.DS_Store: system file should not be vendored" in errors
    assert "skills/demo/demo/.claude: disallowed directory name '.claude'" in errors
    assert "skills/demo/demo/nested: nested skill directories are not supported" in errors
    assert [skill.path for skill in scan.skills] == ["skills/demo/demo"]


def test_scan_rejects_symlinks(tmp_path: Path):
    root = tmp_path / "src"
    write_file(root, "demo/SKILL.md", skill_md("demo"))
    outside = write_file(tmp_path, "outside.md", "outside\n")
    os.symlink(outside, root / "demo" / "link.md")
    os.symlink(tmp_path, root / "linked-dir")
    errors: list[str] = []
    warnings: list[str] = []
    ss.scan_source_dir(root, "demo", errors, warnings)
    assert "skills/demo/demo/link.md: symlinks are not allowed" in errors
    assert "skills/demo/linked-dir: symlinks are not allowed" in errors


def test_scan_requires_at_least_one_skill(tmp_path: Path):
    scan, errors, _ = scan_dir(tmp_path, {"README.md": "No skills here.\n"})
    assert scan.skills == []
    assert errors == ["skills/demo: no skill folders with SKILL.md were found"]


# ---------------------------------------------------------------------------
# Mount copying
# ---------------------------------------------------------------------------


def test_copy_mounts_handles_children_tree_and_file(tmp_path: Path):
    checkout = tmp_path / "checkout"
    write_file(checkout, "skills/one/SKILL.md", skill_md("one"))
    write_file(checkout, "skills/one/note.txt", b"line1\r\nline2\r\n")
    write_file(checkout, "skills/one/raw.bin", b"\x00\r\nkeep\r\n")
    write_file(checkout, "skills/skip/SKILL.md", skill_md("skip"))
    write_file(checkout, "skills/loose.txt", "ignored by children mode\n")
    write_file(checkout, "tree/docs/keep.md", "keep\n")
    write_file(checkout, "tree/docs/drop.md", "drop\n")
    write_file(checkout, "tree/notes.txt", b"a\r\nb\r\n")
    write_file(checkout, "LICENSE", b"MIT License\r\n")
    source = {
        "id": "demo",
        "mounts": [
            {"src": "skills", "dest": "", "mode": "children", "exclude": ["skip", "ghost"]},
            {"src": "tree", "dest": "mirror", "mode": "tree", "exclude": ["docs/drop.md"]},
            {"src": "LICENSE", "dest": "LICENSE", "mode": "file"},
        ],
    }
    stage = tmp_path / "stage"
    notes = ss.copy_mounts(checkout, source, stage)
    assert notes == ["exclude entry 'ghost' was not found upstream in 'skills' for source 'demo'"]
    assert (stage / "one/SKILL.md").read_bytes() == skill_md("one").encode("utf-8")
    assert (stage / "one/note.txt").read_bytes() == b"line1\nline2\n"
    assert (stage / "one/raw.bin").read_bytes() == b"\x00\r\nkeep\r\n"
    assert not (stage / "skip").exists()
    assert not (stage / "loose.txt").exists()
    assert (stage / "mirror/docs/keep.md").read_text(encoding="utf-8") == "keep\n"
    assert not (stage / "mirror/docs/drop.md").exists()
    assert (stage / "mirror/notes.txt").read_bytes() == b"a\nb\n"
    assert (stage / "LICENSE").read_bytes() == b"MIT License\n"


def copy_fixture(
    tmp_path: Path,
    files: dict[str, str | bytes],
    mounts: list[dict[str, Any]],
    symlinks: dict[str, str] | None = None,
) -> tuple[list[str], Path]:
    checkout = tmp_path / "checkout"
    for rel, content in files.items():
        write_file(checkout, rel, content)
    for link_rel, target in (symlinks or {}).items():
        link = checkout / link_rel
        link.parent.mkdir(parents=True, exist_ok=True)
        os.symlink(target, link)
    stage = tmp_path / "stage"
    notes = ss.copy_mounts(checkout, {"id": "demo", "mounts": mounts}, stage)
    return notes, stage


def test_copy_mounts_missing_and_mismatched_paths(tmp_path: Path):
    with pytest.raises(ss.SyncError, match="path not found in upstream checkout: skills"):
        copy_fixture(
            tmp_path, {"LICENSE": "x\n"}, [{"src": "skills", "dest": "", "mode": "children"}]
        )
    with pytest.raises(ss.SyncError, match="expected a regular file upstream: skills"):
        copy_fixture(
            tmp_path,
            {"skills/one/SKILL.md": skill_md("one")},
            [{"src": "skills", "dest": "skills", "mode": "file"}],
        )
    with pytest.raises(ss.SyncError, match="expected a directory upstream: LICENSE"):
        copy_fixture(
            tmp_path,
            {"LICENSE": "MIT License\n"},
            [{"src": "LICENSE", "dest": "", "mode": "children"}],
        )
    with pytest.raises(ss.SyncError, match="expected a directory upstream: LICENSE"):
        copy_fixture(
            tmp_path,
            {"LICENSE": "MIT License\n"},
            [{"src": "LICENSE", "dest": "docs", "mode": "tree"}],
        )


def test_copy_mounts_children_requires_surviving_directory(tmp_path: Path):
    files = {"skills/skip/SKILL.md": skill_md("skip")}
    mounts = [{"src": "skills", "dest": "", "mode": "children", "exclude": ["skip"]}]
    with pytest.raises(ss.SyncError, match="no directories copied from upstream path: skills"):
        copy_fixture(tmp_path, files, mounts)


def test_copy_mounts_rejects_duplicate_output(tmp_path: Path):
    files = {"SKILL.md": "root file\n", "skills/one/SKILL.md": skill_md("one")}
    mounts = [
        {"src": "skills", "dest": "", "mode": "children"},
        {"src": "SKILL.md", "dest": "one/SKILL.md", "mode": "file"},
    ]
    with pytest.raises(ss.SyncError, match="duplicate output path from mount: one/SKILL.md"):
        copy_fixture(tmp_path, files, mounts)


def test_copy_mounts_rejects_symlinks(tmp_path: Path):
    with pytest.raises(ss.SyncError, match="unsupported symlink in upstream content: skills/link"):
        copy_fixture(
            tmp_path / "child",
            {"skills/one/SKILL.md": skill_md("one")},
            [{"src": "skills", "dest": "", "mode": "children"}],
            symlinks={"skills/link": "one"},
        )
    with pytest.raises(ss.SyncError, match="unsupported symlink in upstream content: one/leak"):
        copy_fixture(
            tmp_path / "nested",
            {"tree/one/SKILL.md": skill_md("one")},
            [{"src": "tree", "dest": "", "mode": "tree"}],
            symlinks={"tree/one/leak": "../../outside"},
        )
    with pytest.raises(ss.SyncError, match="unsupported symlink in upstream content: LICENSE"):
        copy_fixture(
            tmp_path / "file",
            {"real.txt": "MIT License\n"},
            [{"src": "LICENSE", "dest": "LICENSE", "mode": "file"}],
            symlinks={"LICENSE": "real.txt"},
        )


def test_sparse_paths_for_file_mounts_uses_parent_directories():
    source = {
        "id": "demo",
        "mounts": [
            {"src": "skills", "dest": "", "mode": "children"},
            {"src": "skills", "dest": "other", "mode": "tree"},
            {"src": "docs/agents.md", "dest": "docs/agents.md", "mode": "file"},
            {"src": "LICENSE", "dest": "LICENSE", "mode": "file"},
            {"src": "agents", "dest": "agents", "mode": "tree"},
        ],
    }
    assert ss.sparse_paths_for(source) == ["skills", "docs", "agents"]


# ---------------------------------------------------------------------------
# Value helpers
# ---------------------------------------------------------------------------


def test_normalize_bytes_rewrites_crlf_only_in_text():
    assert ss.normalize_bytes(b"a\r\nb\r\nc") == b"a\nb\nc"
    binary = b"\x00\x01\r\nbinary\r\n"
    assert ss.normalize_bytes(binary) == binary
    # A NUL byte after the sniffing window counts as text for line-ending purposes.
    late_nul = b"x" * 9000 + b"\x00\r\n"
    assert ss.normalize_bytes(late_nul) == b"x" * 9000 + b"\x00\n"


@pytest.mark.parametrize(
    ("value", "allow_empty", "expected"),
    [
        ("skills/one", False, True),
        ("", False, False),
        ("", True, True),
        ("../outside", False, False),
        ("skills/../one", False, False),
        ("skills/./one", False, False),
        ("/absolute", False, False),
        ("skills/one/", False, False),
        ("skills//one", False, False),
        ("skills\\one", False, False),
        ("skills/one\x00", False, False),
        ("a" * 241, False, False),
        ("a" * 240, False, True),
        (123, True, False),
    ],
)
def test_is_safe_rel_path(value: Any, allow_empty: bool, expected: bool):
    assert ss.is_safe_rel_path(value, allow_empty=allow_empty) is expected


def test_compute_digest_is_order_independent(tmp_path: Path):
    first = write_file(tmp_path, "b.txt", "beta\n")
    second = write_file(tmp_path, "a.txt", "alpha\n")
    digest_one, count_one, bytes_one = ss.compute_digest(tmp_path, [first, second])
    digest_two, count_two, bytes_two = ss.compute_digest(tmp_path, [second, first])
    assert digest_one == digest_two
    assert (count_one, bytes_one) == (count_two, bytes_two) == (2, 11)
    write_file(tmp_path, "a.txt", "changed\n")
    digest_three, _, _ = ss.compute_digest(tmp_path, [first, second])
    assert digest_three != digest_one


def test_catalog_block_extraction_and_replacement(tmp_path: Path):
    text = f"# Title\n\n{ss.CATALOG_START}\nold block\n{ss.CATALOG_END}\n\nFooter\n"
    block, error = ss.extract_catalog_block(text)
    assert error is None
    assert block == "\nold block\n"
    updated = ss.replace_catalog_block(text, "new block")
    assert ss.extract_catalog_block(updated) == ("\nnew block\n", None)
    assert updated.startswith("# Title\n\n<!-- catalog:start -->\nnew block\n<!-- catalog:end -->")

    assert ss.extract_catalog_block("# no markers\n") == (
        "",
        "expected exactly one <!-- catalog:start --> and one <!-- catalog:end --> marker",
    )
    duplicated = text + ss.CATALOG_START + "\n"
    assert ss.extract_catalog_block(duplicated)[1] is not None
    reversed_markers = f"{ss.CATALOG_END}\n{ss.CATALOG_START}\n"
    assert ss.extract_catalog_block(reversed_markers) == (
        "",
        "catalog markers are in the wrong order",
    )


def test_render_catalog_block_rejects_broken_catalog():
    with pytest.raises(ss.SyncError, match="cannot render README catalog block"):
        ss.render_catalog_block({"sources": ["nope"], "skills": []})


# ---------------------------------------------------------------------------
# Full sync against local upstream repositories
# ---------------------------------------------------------------------------


def test_initial_sync_populates_repository_then_noop(tmp_path: Path):
    root, urls, repos = make_sandbox(tmp_path, [alpha_source(), beta_source(), gamma_source()])
    summary_file = tmp_path / "summary.md"

    report = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, now=T1, jobs=2, summary_file=summary_file
    )

    assert report.changed_sources == ["alpha", "beta", "gamma"]
    assert report.removed_sources == []
    assert report.catalog_changed
    assert report.readme_changed
    assert not report.no_changes
    assert (report.source_count, report.skill_count) == (3, 4)
    assert report.notes == []

    catalog_text = (root / "catalog.json").read_text(encoding="utf-8")
    assert catalog_text == ss.dump_catalog(json.loads(catalog_text))
    catalog = json.loads(catalog_text)
    assert catalog["schema_version"] == 1
    assert catalog["updated_at"] == T1
    assert (catalog["source_count"], catalog["skill_count"]) == (3, 4)
    assert catalog["total_files"] == 14
    assert [entry["id"] for entry in catalog["sources"]] == ["alpha", "beta", "gamma"]
    assert [entry["id"] for entry in catalog["skills"]] == [
        "alpha/one",
        "alpha/two",
        "beta/beta-one",
        "gamma/gamma-skill",
    ]

    for source_id, repo_name, expected_files in (
        ("alpha", "alpha", 5),
        ("beta", "beta", 6),
        ("gamma", "gamma", 3),
    ):
        entry = source_entry(catalog, source_id)
        assert entry["commit"] == git(repos[repo_name], "rev-parse", "HEAD")
        assert entry["synced_at"] == T1
        assert entry["url"] == f"https://github.com/owner/{repo_name}"
        assert entry["path"] == f"skills/{source_id}"
        assert entry["file_count"] == expected_files
        assert DIGEST_PATTERN.fullmatch(entry["digest"])
    assert catalog["total_bytes"] == sum(entry["bytes"] for entry in catalog["sources"])

    assert skill_entry(catalog, "alpha/one") == {
        "id": "alpha/one",
        "name": "one",
        "source": "alpha",
        "path": "skills/alpha/one",
        "description": "First alpha skill.",
        "file_count": 2,
        "bytes": skill_entry(catalog, "alpha/one")["bytes"],
        "digest": skill_entry(catalog, "alpha/one")["digest"],
    }
    assert skill_entry(catalog, "beta/beta-one")["path"] == "skills/beta/skills/beta-one"
    assert skill_entry(catalog, "gamma/gamma-skill")["path"] == "skills/gamma/gamma-skill"

    # Flat layout with children mounts, exclusions, CRLF normalization, binary passthrough.
    alpha_dir = root / "skills" / "alpha"
    assert (alpha_dir / "one" / "SKILL.md").is_file()
    assert (alpha_dir / "one" / "references" / "guide.md").is_file()
    assert b"\r\n" in (repos["alpha"] / "skills/two/SKILL.md").read_bytes()
    assert (alpha_dir / "two" / "SKILL.md").read_bytes() == skill_md(
        "two", "Second alpha skill."
    ).encode("utf-8")
    assert (alpha_dir / "two" / "data.bin").read_bytes() == b"\x00\x01alpha\r\nbinary\r\npayload"
    assert (alpha_dir / "LICENSE").read_bytes() == MIT_TEXT.encode("utf-8")
    assert not (alpha_dir / "skip").exists()
    assert not (alpha_dir / "README.md").exists()

    # Mirrored layout keeps relative links working and skips unmounted upstream files.
    beta_dir = root / "skills" / "beta"
    assert (beta_dir / "skills" / "beta-one" / "SKILL.md").is_file()
    assert (beta_dir / "skills" / "beta-one" / "assets" / "note.txt").read_text(
        encoding="utf-8"
    ) == "asset\n"
    assert (beta_dir / "agents" / "helper.md").is_file()
    assert (beta_dir / "references" / "ref.md").is_file()
    assert (beta_dir / "docs" / "agents.md").read_text(encoding="utf-8") == "# Agents doc\n"
    assert (beta_dir / "LICENSE").read_bytes() == APACHE_TEXT.encode("utf-8")
    assert not (beta_dir / "docs" / "unused.md").exists()
    assert not (beta_dir / "tools").exists()
    assert not (beta_dir / "README.md").exists()
    assert (
        (beta_dir / "skills" / "beta-one" / "SKILL.md")
        .read_text(encoding="utf-8")
        .startswith("---\nname: beta-one\n")
    )

    # Hidden upstream folder is flattened.
    assert (root / "skills" / "gamma" / "gamma-skill" / "SKILL.md").is_file()
    assert (root / "skills" / "gamma" / "gamma-skill" / "extra.txt").is_file()
    assert not (root / "skills" / "gamma" / ".claude").exists()

    errors, warnings = ss.run_checks(root)
    assert errors == []
    assert warnings == []

    readme = (root / "README.md").read_text(encoding="utf-8")
    assert readme.startswith("# Test Collection\n\nIntro paragraph.\n\n<!-- catalog:start -->")
    assert readme.rstrip().endswith("Outro paragraph.")
    block, marker_error = ss.extract_catalog_block(readme)
    assert marker_error is None
    block_lines = block.strip().splitlines()
    assert block_lines[0] == (
        f"**3 sources · 4 skills · 14 files · {ss.human_size(catalog['total_bytes'])}** · "
        "Last upstream update: 2026-01-10"
    )
    alpha_head = source_entry(catalog, "alpha")["commit"]
    assert (
        "| [Alpha Skills](skills/alpha) | Engineering | 2 | MIT | "
        f"[owner/alpha](https://github.com/owner/alpha) `{alpha_head[:7]}` | 2026-01-10 |"
    ) in block
    assert "[one](skills/alpha/one/SKILL.md)" in block
    assert "[beta-one](skills/beta/skills/beta-one/SKILL.md)" in block
    assert (
        "<summary><strong>Alpha Skills</strong> — 2 skills · "
        "Alpha &lt;skills&gt; &amp; tools for testing.</summary>"
    ) in block

    summary_text = summary_file.read_text(encoding="utf-8")
    assert summary_text == report.summary
    assert summary_text.startswith("Synced 3 source changes across 3 sources (4 skills).\n")
    assert f"- added owner/alpha at {alpha_head[:7]} (2 skills)" in summary_text
    assert (
        f"- added owner/beta at {source_entry(catalog, 'beta')['commit'][:7]} (1 skill)"
        in summary_text
    )
    assert (
        f"- added owner/gamma at {source_entry(catalog, 'gamma')['commit'][:7]} (1 skill)"
        in summary_text
    )

    # A second run with identical upstreams must not touch a single byte.
    clean = snapshot(root)
    report_again = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, now=T2, summary_file=summary_file
    )
    assert report_again.no_changes
    assert report_again.changed_sources == []
    assert report_again.removed_sources == []
    assert not report_again.catalog_changed
    assert not report_again.readme_changed
    assert report_again.summary == "No upstream changes.\n"
    assert summary_file.read_text(encoding="utf-8") == "No upstream changes.\n"
    assert snapshot(root) == clean
    assert backup_dirs(root) == []


def test_unrelated_upstream_commit_is_ignored_until_content_changes(tmp_path: Path):
    root, urls, repos = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    alpha_repo = repos["alpha"]
    alpha_head_1 = git(alpha_repo, "rev-parse", "HEAD")
    beta_head_1 = git(repos["beta"], "rev-parse", "HEAD")
    clean = snapshot(root)

    # A commit that does not touch any mounted path must not advance the catalog.
    write_file(alpha_repo, "UNRELATED.md", "notes\n")
    alpha_head_2 = commit_all(alpha_repo, "unrelated change")
    assert alpha_head_2 != alpha_head_1
    summary_file = tmp_path / "summary.md"
    report = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, now=T2, summary_file=summary_file
    )
    assert report.no_changes
    assert report.summary == "No upstream changes.\n"
    assert snapshot(root) == clean
    catalog = read_catalog(root)
    assert source_entry(catalog, "alpha")["commit"] == alpha_head_1
    assert source_entry(catalog, "alpha")["synced_at"] == T1
    assert catalog["updated_at"] == T1

    # Adding a skill updates the entry, timestamp and README.
    write_file(alpha_repo, "skills/three/SKILL.md", skill_md("three", "Third alpha skill."))
    alpha_head_3 = commit_all(alpha_repo, "add third skill")
    report = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, now=T3, summary_file=summary_file
    )
    assert report.changed_sources == ["alpha"]
    assert report.catalog_changed and report.readme_changed
    assert not report.no_changes
    catalog = read_catalog(root)
    alpha_entry = source_entry(catalog, "alpha")
    assert alpha_entry["commit"] == alpha_head_3
    assert alpha_entry["synced_at"] == T3
    assert alpha_entry["skill_count"] == 3
    beta_entry = source_entry(catalog, "beta")
    assert beta_entry["commit"] == beta_head_1
    assert beta_entry["synced_at"] == T1
    assert catalog["updated_at"] == T3
    assert (catalog["source_count"], catalog["skill_count"]) == (2, 4)
    assert "alpha/three" in [entry["id"] for entry in catalog["skills"]]
    assert (root / "skills/alpha/three/SKILL.md").read_text(encoding="utf-8") == skill_md(
        "three", "Third alpha skill."
    )
    assert not (root / "skills/alpha/UNRELATED.md").exists()

    summary = summary_file.read_text(encoding="utf-8")
    assert summary == report.summary
    assert summary.startswith("Synced 1 source change across 2 sources (4 skills).\n")
    assert (
        f"- owner/alpha: {alpha_head_1[:7]} -> {alpha_head_3[:7]} (3 skills, skills 2 -> 3)"
        in summary
    )

    readme = (root / "README.md").read_text(encoding="utf-8")
    assert f"`{alpha_head_3[:7]}`" in readme
    assert f"`{alpha_head_1[:7]}`" not in readme
    assert "[three](skills/alpha/three/SKILL.md)" in readme
    assert ss.run_checks(root) == ([], [])

    # Editing existing content advances the commit without a skill-count note.
    write_file(alpha_repo, "skills/one/SKILL.md", skill_md("one", "Updated alpha skill."))
    alpha_head_4 = commit_all(alpha_repo, "edit first skill")
    report = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, now=T4, summary_file=summary_file
    )
    assert report.changed_sources == ["alpha"]
    catalog = read_catalog(root)
    assert source_entry(catalog, "alpha")["commit"] == alpha_head_4
    assert source_entry(catalog, "alpha")["synced_at"] == T4
    assert catalog["updated_at"] == T4
    assert skill_entry(catalog, "alpha/one")["description"] == "Updated alpha skill."
    assert (
        f"- owner/alpha: {alpha_head_3[:7]} -> {alpha_head_4[:7]} (3 skills)\n"
        in summary_file.read_text(encoding="utf-8")
    )
    assert ss.run_checks(root) == ([], [])


@pytest.mark.parametrize(
    ("mutation", "fragment"),
    [
        ("missing_description", "front matter is missing 'description'"),
        ("long_description", "hard limit 2000"),
        ("bad_yaml", "invalid YAML front matter"),
        ("name_mismatch", "does not match folder 'one'"),
        ("missing_mount", "path not found in upstream checkout: LICENSE"),
        ("nested_skill", "nested skill directories are not supported"),
    ],
)
def test_invalid_upstream_leaves_repository_unchanged(tmp_path: Path, mutation: str, fragment: str):
    root, urls, repos = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    clean = snapshot(root)
    alpha_repo = repos["alpha"]

    if mutation == "missing_description":
        write_file(alpha_repo, "skills/one/SKILL.md", "---\nname: one\n---\n\nNo description.\n")
    elif mutation == "long_description":
        write_file(alpha_repo, "skills/one/SKILL.md", skill_md("one", "a" * 2001))
    elif mutation == "bad_yaml":
        write_file(alpha_repo, "skills/one/SKILL.md", "---\nname: [broken\n---\n")
    elif mutation == "name_mismatch":
        write_file(alpha_repo, "skills/one/SKILL.md", skill_md("renamed", "Mismatched name."))
    elif mutation == "missing_mount":
        git(alpha_repo, "rm", "-q", "LICENSE")
    elif mutation == "nested_skill":
        write_file(alpha_repo, "skills/one/nested/SKILL.md", skill_md("nested"))
    else:  # pragma: no cover - guards against a typo in the parametrization
        raise AssertionError(mutation)
    commit_all(alpha_repo, f"break upstream: {mutation}")

    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T2)
    message = str(excinfo.value)
    assert "no repository files were changed" in message
    assert fragment in message, message
    assert snapshot(root) == clean
    assert backup_dirs(root) == []


def test_post_apply_validation_failure_rolls_back_everything(tmp_path: Path):
    root, urls, repos = make_sandbox(tmp_path, [alpha_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)

    # Stage a new source without adding its attribution, and change alpha at the same time.
    write_manifest(root, make_manifest(alpha_source(), beta_source()))
    write_file(repos["alpha"], "skills/one/SKILL.md", skill_md("one", "Changed alpha skill."))
    commit_all(repos["alpha"], "change alpha skill")
    before = snapshot(root)

    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T2)
    message = str(excinfo.value)
    assert "validation after sync failed" in message
    assert "changes were rolled back" in message
    assert (
        "THIRD_PARTY_NOTICES.md: missing attribution entry for https://github.com/owner/beta"
        in message
    )

    assert snapshot(root) == before
    assert not (root / "skills" / "beta").exists()
    assert (root / "skills/alpha/one/SKILL.md").read_text(encoding="utf-8") == skill_md(
        "one", "First alpha skill."
    )
    assert [entry["id"] for entry in read_catalog(root)["sources"]] == ["alpha"]
    assert backup_dirs(root) == []


def test_fetch_failures_leave_repository_unchanged(tmp_path: Path):
    root, urls, repos = make_sandbox(tmp_path, [alpha_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    clean = snapshot(root)

    # Unknown branch.
    write_manifest(root, make_manifest(alpha_source(ref="missing-branch")))
    before = snapshot(root)
    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T2, jobs=1)
    message = str(excinfo.value)
    assert "failed to prepare upstream sources" in message
    assert "no repository files were changed" in message
    assert "owner/alpha" in message
    assert snapshot(root) == before and before != clean

    # Unreachable repository URL.
    write_manifest(root, make_manifest(alpha_source()))
    missing_url = (tmp_path / "does-not-exist.git").as_uri()
    before = snapshot(root)
    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=lambda repo: missing_url, now=T2, jobs=2)
    assert "failed to prepare upstream sources" in str(excinfo.value)
    assert snapshot(root) == before
    assert backup_dirs(root) == []


def test_dropped_source_and_stale_entries_are_removed(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source(), beta_source(), gamma_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    initial = read_catalog(root)

    write_manifest(root, make_manifest(alpha_source(), beta_source()))
    write_file(root, "skills/ghost/leftover.txt", "stale\n")
    write_file(root, "skills/README.md", "stale file\n")
    report = ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T2)

    assert report.removed_sources == ["gamma"]
    assert report.changed_sources == []
    assert report.catalog_changed and report.readme_changed
    assert not (root / "skills/gamma").exists()
    assert not (root / "skills/ghost").exists()
    assert not (root / "skills/README.md").exists()
    catalog = read_catalog(root)
    assert [entry["id"] for entry in catalog["sources"]] == ["alpha", "beta"]
    assert [entry["id"] for entry in catalog["skills"]] == [
        "alpha/one",
        "alpha/two",
        "beta/beta-one",
    ]
    assert source_entry(catalog, "alpha") == source_entry(initial, "alpha")
    assert source_entry(catalog, "beta") == source_entry(initial, "beta")
    assert catalog["updated_at"] == T1
    assert report.summary.startswith("Synced 1 source change across 2 sources (3 skills).\n")
    assert "- removed owner/gamma" in report.summary
    assert "skills/gamma" not in (root / "README.md").read_text(encoding="utf-8")
    assert ss.run_checks(root) == ([], [])


def test_tampered_skill_is_detected_and_healed_by_sync(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    clean = snapshot(root)
    original_catalog = read_catalog(root)

    write_file(root, "skills/alpha/one/SKILL.md", skill_md("one", "Tampered description."))
    errors, _ = ss.run_checks(root)
    assert "catalog.json: skill 'alpha/one' is out of date: description, bytes, digest" in errors
    assert (
        "catalog.json: source 'alpha' field 'bytes' does not match the files on disk; run a full sync"
        in errors
    )
    assert (
        "catalog.json: source 'alpha' field 'digest' does not match the files on disk; run a full sync"
        in errors
    )

    summary_file = tmp_path / "summary.md"
    report = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, now=T2, summary_file=summary_file
    )
    assert report.changed_sources == ["alpha"]
    assert not report.catalog_changed
    assert not report.readme_changed
    assert report.summary.startswith("Synced 1 source change across 2 sources (3 skills).\n")
    alpha_entry = source_entry(read_catalog(root), "alpha")
    assert alpha_entry == source_entry(original_catalog, "alpha")
    assert (
        f"- owner/alpha: restored vendored files to match upstream at "
        f"{alpha_entry['commit'][:7]} (2 skills)\n" in summary_file.read_text(encoding="utf-8")
    )
    assert snapshot(root) == clean
    assert ss.run_checks(root) == ([], [])


def test_sync_repairs_readme_block_drift(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    clean = snapshot(root)

    readme_path = root / "README.md"
    readme_path.write_text(
        readme_path.read_text(encoding="utf-8").replace(
            "skills/alpha/one/SKILL.md", "skills/alpha/one/WRONG.md"
        ),
        encoding="utf-8",
    )
    errors, _ = ss.run_checks(root)
    assert errors == [
        "README.md: catalog block is out of date; run: python scripts/skills_sync.py sync"
    ]

    report = ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T2)
    assert report.changed_sources == []
    assert report.readme_changed
    assert not report.catalog_changed
    assert not report.no_changes
    assert report.summary == "No upstream changes.\n"
    assert snapshot(root) == clean
    assert ss.run_checks(root) == ([], [])


def test_sync_rebuilds_missing_catalog(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    (root / "catalog.json").unlink()
    errors, _ = ss.run_checks(root)
    assert "catalog.json is missing" in errors

    report = ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T2)
    assert report.changed_sources == ["alpha", "beta"]
    assert report.catalog_changed and report.readme_changed
    catalog = read_catalog(root)
    assert catalog["updated_at"] == T2
    assert all(entry["synced_at"] == T2 for entry in catalog["sources"])
    assert ss.run_checks(root) == ([], [])


# ---------------------------------------------------------------------------
# Selective sync (--only)
# ---------------------------------------------------------------------------


def test_only_syncs_selected_source_and_preserves_others(tmp_path: Path):
    root, urls, repos = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    before = read_catalog(root)
    beta_disk_before = snapshot(root / "skills" / "beta")

    write_file(repos["alpha"], "skills/one/SKILL.md", skill_md("one", "Updated alpha skill."))
    alpha_head = commit_all(repos["alpha"], "update alpha skill")
    summary_file = tmp_path / "summary.md"
    report = ss.sync_collection(
        root, clone_url_fn=urls.__getitem__, only=["alpha"], now=T2, summary_file=summary_file
    )

    assert report.changed_sources == ["alpha"]
    assert report.removed_sources == []
    catalog = read_catalog(root)
    alpha_entry = source_entry(catalog, "alpha")
    assert alpha_entry["commit"] == alpha_head
    assert alpha_entry["synced_at"] == T2
    assert source_entry(catalog, "beta") == source_entry(before, "beta")
    assert skill_entry(catalog, "alpha/one")["description"] == "Updated alpha skill."
    assert skill_entry(catalog, "beta/beta-one") == skill_entry(before, "beta/beta-one")
    assert catalog["updated_at"] == T2
    assert snapshot(root / "skills" / "beta") == beta_disk_before
    assert report.summary.startswith("Synced 1 source change across 2 sources (3 skills).\n")
    assert ss.run_checks(root) == ([], [])


def test_only_rejects_unknown_and_uninitialized_sources(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, only=["nope"], now=T1)
    assert "unknown source id(s) for --only: nope" in str(excinfo.value)

    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, only=["alpha"], now=T1)
    assert "source 'beta' has no valid catalog entry; run a full sync without --only" in str(
        excinfo.value
    )
    assert not (root / "skills").exists()
    assert not (root / "catalog.json").exists()


def test_only_requires_valid_catalog_entry_for_untouched_source(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    catalog = read_catalog(root)
    for entry in catalog["sources"]:
        if entry["id"] == "beta":
            entry["commit"] = "not-a-sha"
    write_file(root, "catalog.json", ss.dump_catalog(catalog))

    with pytest.raises(ss.SyncError) as excinfo:
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, only=["alpha"], now=T2)
    assert "source 'beta' has no valid catalog entry; run a full sync without --only" in str(
        excinfo.value
    )


def test_sync_rejects_bad_timestamp_override(tmp_path: Path):
    root, urls, _ = make_sandbox(tmp_path, [alpha_source()])
    with pytest.raises(ss.SyncError, match="--now must use the YYYY-MM-DDTHH:MM:SSZ format"):
        ss.sync_collection(root, clone_url_fn=urls.__getitem__, now="2026-01-10 03:17")


# ---------------------------------------------------------------------------
# Warnings and license coverage
# ---------------------------------------------------------------------------


def test_duplicate_skill_names_across_sources_warn_but_sync(tmp_path: Path):
    files = {
        "alpha": {
            "LICENSE": MIT_TEXT,
            "skills/shared/SKILL.md": skill_md("shared", "Alpha shared skill."),
            "skills/alpha-only/SKILL.md": skill_md("alpha-only", "Alpha only."),
        },
        "beta": {
            "LICENSE": MIT_TEXT,
            "skills/shared/SKILL.md": skill_md("shared", "Beta shared skill."),
        },
    }
    flat_mounts = [
        {"src": "skills", "dest": "", "mode": "children"},
        {"src": "LICENSE", "dest": "LICENSE", "mode": "file"},
    ]
    alpha = alpha_source(mounts=copy.deepcopy(flat_mounts))
    beta = beta_source()
    beta["license"] = "MIT"
    beta["mounts"] = copy.deepcopy(flat_mounts)
    root, urls, _ = make_sandbox(tmp_path, [alpha, beta], files=files)
    report = ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    assert report.notes == []
    errors, warnings = ss.run_checks(root)
    assert errors == []
    assert warnings == [
        "skill name 'shared' appears in multiple sources: alpha/shared, beta/shared "
        "(uniqueness is guaranteed by the source-prefixed id)"
    ]
    catalog = read_catalog(root)
    assert [entry["id"] for entry in catalog["skills"]] == [
        "alpha/alpha-only",
        "alpha/shared",
        "beta/shared",
    ]
    assert skill_entry(catalog, "alpha/shared")["description"] == "Alpha shared skill."
    assert skill_entry(catalog, "beta/shared")["description"] == "Beta shared skill."
    readme = (root / "README.md").read_text(encoding="utf-8")
    assert "[shared](skills/alpha/shared/SKILL.md)" in readme
    assert "[shared](skills/beta/shared/SKILL.md)" in readme


def test_long_description_warns_and_is_recorded(tmp_path: Path):
    description = " ".join(["word"] * 250)
    assert len(description) == 1249
    files = {"alpha": {**alpha_files(), "skills/one/SKILL.md": skill_md("one", description)}}
    root, urls, _ = make_sandbox(tmp_path, [alpha_source()], files=files)

    report = ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    expected_warning = "skills/alpha/one: description is 1249 characters (advisory limit 1024)"
    assert report.notes == [expected_warning]
    assert skill_entry(read_catalog(root), "alpha/one")["description"] == description
    errors, warnings = ss.run_checks(root)
    assert errors == []
    assert warnings == [expected_warning]


def test_per_skill_license_files_satisfy_coverage(tmp_path: Path):
    files = {
        "alpha": {
            "THIRD_PARTY_NOTICES.md": "# Upstream notices\n",
            "skills/first/SKILL.md": skill_md("first", "First skill."),
            "skills/first/LICENSE.txt": APACHE_TEXT,
            "skills/second/SKILL.md": skill_md("second", "Second skill."),
            "skills/second/LICENSE.txt": APACHE_TEXT,
        }
    }
    source = {
        "id": "anthropic-like",
        "name": "Per-skill licensed source",
        "repo": "owner/alpha",
        "ref": "main",
        "category": "Documents",
        "license": "Apache-2.0",
        "summary": "Source without a root license file.",
        "mounts": [
            {"src": "skills", "dest": "", "mode": "children"},
            {"src": "THIRD_PARTY_NOTICES.md", "dest": "THIRD_PARTY_NOTICES.md", "mode": "file"},
        ],
    }
    root, urls, _ = make_sandbox(tmp_path, [source], files=files)
    report = ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    assert report.notes == []
    assert ss.run_checks(root) == ([], [])
    assert (root / "skills/anthropic-like/THIRD_PARTY_NOTICES.md").is_file()

    (root / "skills/anthropic-like/second/LICENSE.txt").unlink()
    errors, _ = ss.run_checks(root)
    assert (
        "skills/anthropic-like/second: no license file found "
        "(add a source-level LICENSE or a per-skill license)"
    ) in errors


# ---------------------------------------------------------------------------
# Offline validation (run_checks)
# ---------------------------------------------------------------------------


@pytest.fixture
def synced_basic(tmp_path: Path) -> tuple[Path, dict[str, str], dict[str, Path]]:
    root, urls, repos = make_sandbox(tmp_path, [alpha_source(), beta_source()])
    ss.sync_collection(root, clone_url_fn=urls.__getitem__, now=T1)
    assert ss.run_checks(root) == ([], [])
    return root, urls, repos


def _drop_readme_markers(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, "README.md", "# Test Collection\n\nNo markers here.\n")


def _drift_readme_block(root: Path, repos: dict[str, Path]) -> None:
    readme_path = root / "README.md"
    readme_path.write_text(
        readme_path.read_text(encoding="utf-8").replace(
            "skills/alpha/one/SKILL.md", "skills/alpha/one/NOPE.md"
        ),
        encoding="utf-8",
    )


def _add_extra_doc(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, "docs/NOTES.md", "# Notes\n")


def _add_extra_workflow(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, ".github/workflows/deploy.yml", "name: Deploy\n")


def _rename_workflow(root: Path, repos: dict[str, Path]) -> None:
    (root / ".github/workflows/ci.yml").rename(root / ".github/workflows/main.yml")


def _remove_roadmap(root: Path, repos: dict[str, Path]) -> None:
    (root / "docs/ROADMAP.md").unlink()


def _remove_license(root: Path, repos: dict[str, Path]) -> None:
    (root / "LICENSE").unlink()


def _wrong_license_text(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, "skills/alpha/LICENSE", APACHE_TEXT)


def _drop_notice(root: Path, repos: dict[str, Path]) -> None:
    notices = root / "THIRD_PARTY_NOTICES.md"
    lines = [
        line
        for line in notices.read_text(encoding="utf-8").splitlines()
        if "owner/beta" not in line
    ]
    write_file(root, "THIRD_PARTY_NOTICES.md", "\n".join(lines) + "\n")


def _add_stray_skill_dir(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, "skills/stray/file.txt", "stray\n")


def _remove_beta_dir(root: Path, repos: dict[str, Path]) -> None:
    shutil.rmtree(root / "skills/beta")


def _compact_catalog(root: Path, repos: dict[str, Path]) -> None:
    catalog = read_catalog(root)
    write_file(root, "catalog.json", json.dumps(catalog, separators=(",", ":")) + "\n")


def _tamper_catalog_count(root: Path, repos: dict[str, Path]) -> None:
    catalog = read_catalog(root)
    catalog["sources"][0]["skill_count"] = 99
    write_file(root, "catalog.json", ss.dump_catalog(catalog))


def _remove_catalog(root: Path, repos: dict[str, Path]) -> None:
    (root / "catalog.json").unlink()


def _break_manifest(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, "sources.json", "{broken")


def _add_disallowed_file(root: Path, repos: dict[str, Path]) -> None:
    write_file(root, "skills/alpha/one/AGENTS.md", "tool instructions\n")


@pytest.mark.parametrize(
    ("mutate", "fragment"),
    [
        (
            _drop_readme_markers,
            "README.md: expected exactly one <!-- catalog:start --> and one <!-- catalog:end --> marker",
        ),
        (
            _drift_readme_block,
            "README.md: catalog block is out of date; run: python scripts/skills_sync.py sync",
        ),
        (_add_extra_doc, "unexpected entry in docs/: NOTES.md"),
        (
            _add_extra_workflow,
            ".github/workflows must contain only ci.yml (found: ci.yml, deploy.yml)",
        ),
        (_rename_workflow, ".github/workflows must contain only ci.yml (found: main.yml)"),
        (_remove_roadmap, "required file is missing: docs/ROADMAP.md"),
        (_remove_license, "required file is missing: LICENSE"),
        (_wrong_license_text, "does not contain the MIT License text expected for 'alpha'"),
        (
            _drop_notice,
            "THIRD_PARTY_NOTICES.md: missing attribution entry for https://github.com/owner/beta",
        ),
        (_add_stray_skill_dir, "unexpected entries in skills/: stray"),
        (_remove_beta_dir, "missing source folders in skills/: beta"),
        (
            _compact_catalog,
            "catalog.json: file is not canonically formatted; run: python scripts/skills_sync.py sync",
        ),
        (
            _tamper_catalog_count,
            "catalog.json: source 'alpha' field 'skill_count' does not match the files on disk; run a full sync",
        ),
        (_remove_catalog, "catalog.json is missing"),
        (_break_manifest, "sources.json: cannot parse JSON"),
        (_add_disallowed_file, "skills/alpha/one/AGENTS.md: disallowed file name 'AGENTS.md'"),
    ],
)
def test_check_reports_collection_problems(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]],
    mutate: Any,
    fragment: str,
):
    root, _, repos = synced_basic
    mutate(root, repos)
    errors, _ = ss.run_checks(root)
    assert any(fragment in error for error in errors), errors


def test_check_accepts_local_session_log_but_not_other_docs(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]],
):
    root, _, _ = synced_basic
    write_file(root, "docs/SESSION_LOG.md", "# Local session log\n")
    assert ss.run_checks(root) == ([], [])
    write_file(root, "docs/EXTRA.md", "# Extra\n")
    errors, _ = ss.run_checks(root)
    assert errors == ["unexpected entry in docs/: EXTRA.md"]


def test_check_reports_compact_catalog_as_only_error(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]],
):
    root, _, repos = synced_basic
    _compact_catalog(root, repos)
    errors, warnings = ss.run_checks(root)
    assert errors == [
        "catalog.json: file is not canonically formatted; run: python scripts/skills_sync.py sync"
    ]
    assert warnings == []


def test_check_reports_missing_workflow_file(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]],
):
    root, _, _ = synced_basic
    (root / ".github/workflows/ci.yml").unlink()
    errors, _ = ss.run_checks(root)
    assert "required file is missing: .github/workflows/ci.yml" in errors
    assert ".github/workflows must contain only ci.yml (found: nothing)" in errors


def test_check_reports_missing_skills_directory(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]],
):
    root, _, _ = synced_basic
    shutil.rmtree(root / "skills")
    errors, _ = ss.run_checks(root)
    assert "skills/ directory is missing" in errors


def test_check_reports_missing_docs_directory(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]],
):
    root, _, _ = synced_basic
    shutil.rmtree(root / "docs")
    errors, _ = ss.run_checks(root)
    assert "required file is missing: docs/ARCHITECTURE.md" in errors
    assert "required file is missing: docs/DECISIONS.md" in errors
    assert "required file is missing: docs/PROJECT_STATUS.md" in errors
    assert "required file is missing: docs/ROADMAP.md" in errors


def test_check_validates_real_repository_files_exist():
    for rel in ss.REQUIRED_FILES:
        if rel in {"catalog.json"} or rel.startswith("docs/"):
            continue
        assert (REPO_ROOT / rel).is_file(), rel


# ---------------------------------------------------------------------------
# Command line interface
# ---------------------------------------------------------------------------


def test_cli_check_reports_status(
    synced_basic: tuple[Path, dict[str, str], dict[str, Path]], capsys
):
    root, _, _ = synced_basic
    assert ss.main(["check", "--repo-root", str(root)]) == 0
    captured = capsys.readouterr()
    catalog = read_catalog(root)
    expected = (
        f"Collection OK: {catalog['source_count']} sources, {catalog['skill_count']} skills, "
        f"{catalog['total_files']:,} files, {ss.human_size(catalog['total_bytes'])}."
    )
    assert captured.out.strip() == expected
    assert captured.err == ""

    (root / "LICENSE").unlink()
    write_file(root, "docs/EXTRA.md", "# Extra\n")
    assert ss.main(["check", "--repo-root", str(root)]) == 1
    captured = capsys.readouterr()
    assert "error: required file is missing: LICENSE" in captured.err
    assert "error: unexpected entry in docs/: EXTRA.md" in captured.err
    assert "Collection check failed with 2 error(s)." in captured.err
    assert captured.out == ""


def test_cli_check_on_empty_directory_fails(tmp_path: Path, capsys):
    assert ss.main(["check", "--repo-root", str(tmp_path)]) == 1
    captured = capsys.readouterr()
    assert "error: sources.json is missing" in captured.err
    assert "Collection check failed" in captured.err


def test_cli_sync_forwards_options(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    captured: dict[str, Any] = {}

    def fake_sync(repo_root: Path, **kwargs: Any) -> ss.SyncReport:
        captured["repo_root"] = repo_root
        captured.update(kwargs)
        return ss.SyncReport(
            source_count=2,
            skill_count=3,
            changed_sources=[],
            removed_sources=[],
            catalog_changed=False,
            readme_changed=False,
            summary="No upstream changes.\n",
            notes=[],
        )

    monkeypatch.setattr(ss, "sync_collection", fake_sync)
    summary_path = tmp_path / "summary.md"
    exit_code = ss.main(
        [
            "sync",
            "--repo-root",
            str(tmp_path),
            "--only",
            "alpha",
            "--only",
            "beta",
            "--jobs",
            "2",
            "--now",
            T2,
            "--summary-file",
            str(summary_path),
            "--keep-work",
        ]
    )
    assert exit_code == 0
    assert captured == {
        "repo_root": tmp_path.resolve(),
        "only": ["alpha", "beta"],
        "jobs": 2,
        "now": T2,
        "summary_file": summary_path,
        "keep_work": True,
    }


def test_cli_sync_errors_exit_nonzero(tmp_path: Path, capsys):
    assert ss.main(["sync", "--repo-root", str(tmp_path)]) == 1
    captured = capsys.readouterr()
    assert captured.err.startswith("error: invalid sources.json:")
    assert "sources.json is missing" in captured.err

    root, _, _ = make_sandbox(tmp_path, [alpha_source()])
    assert ss.main(["sync", "--repo-root", str(root), "--now", "not-a-timestamp"]) == 1
    captured = capsys.readouterr()
    assert "error: --now must use the YYYY-MM-DDTHH:MM:SSZ format" in captured.err

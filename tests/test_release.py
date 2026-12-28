"""Offline tests for scripts/release.py."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import tarfile
from pathlib import Path

import pytest
import release as rel

CHANGELOG = """# Changelog

Intro paragraph.

## [Unreleased]

- Upcoming work.

## [1.2.0-rc.1] - 2026-12-29

### Added

- Release candidate notes.

## [1.2.0] - 2026-12-30

### Added

- Second release notes.

## [1.0.0] - 2026-12-27

### Added

- Initial public release.

- Second bullet.

[Unreleased]: https://example.com/compare/v1.0.0...HEAD
[1.2.0]: https://example.com/releases/tag/v1.2.0
[1.0.0]: https://example.com/releases/tag/v1.0.0
"""

MTIME = 1_700_000_000


def write_file(root: Path, rel_path: str, content: str | bytes) -> Path:
    path = root / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
    return path


def make_release_repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    write_file(root, "README.md", "# Collection\n")
    write_file(root, "CHANGELOG.md", CHANGELOG)
    write_file(root, "LICENSE", "MIT License\n\nCopyright (c) 2026 Alaa\n")
    write_file(root, "THIRD_PARTY_NOTICES.md", "# Third-Party Notices\n")
    write_file(root, "sources.json", json.dumps({"schema_version": 1, "sources": []}) + "\n")
    write_file(root, "catalog.json", json.dumps({"schema_version": 1}) + "\n")
    write_file(root, "audit.json", json.dumps({"schema_version": 1}) + "\n")
    write_file(root, "site/index.html", "<!DOCTYPE html>\n")
    for name in ("ARCHITECTURE", "DECISIONS", "PROJECT_STATUS", "ROADMAP"):
        write_file(root, f"docs/{name}.md", f"# {name.title()}\n")
    write_file(root, "skills/alpha/one/SKILL.md", "---\nname: one\ndescription: One.\n---\n")
    write_file(root, "skills/alpha/one/LICENSE", "MIT License\n")
    # Files that exist in a working tree but must never ship in a release archive.
    write_file(root, "AGENTS.md", "# Local maintainer notes\n")
    write_file(root, "docs/SESSION_LOG.md", "# Local session log\n")
    write_file(root, "tests/test_something.py", "def test_ok():\n    assert True\n")
    write_file(root, "scripts/release.py", "# script\n")
    write_file(root, "scripts/skills_sync.py", "# script\n")
    write_file(root, ".github/workflows/ci.yml", "name: CI\n")
    write_file(root, ".gitignore", "dist/\n")
    write_file(root, "dist/old-artifact.tar.gz", b"old")
    write_file(root, "notes/todo.txt", "not released\n")
    return root


def expected_members(prefix: str) -> list[str]:
    names = [
        "VERSION",
        "README.md",
        "CHANGELOG.md",
        "LICENSE",
        "THIRD_PARTY_NOTICES.md",
        "sources.json",
        "catalog.json",
        "audit.json",
        "site/index.html",
        "docs/ARCHITECTURE.md",
        "docs/DECISIONS.md",
        "docs/PROJECT_STATUS.md",
        "docs/ROADMAP.md",
        "skills/alpha/one/SKILL.md",
        "skills/alpha/one/LICENSE",
    ]
    return sorted(f"{prefix}/{name}" for name in names)


def git(repo: Path, *args: str, env: dict[str, str] | None = None) -> str:
    full_env = os.environ.copy()
    full_env.update(
        {
            "GIT_AUTHOR_NAME": "Alaa",
            "GIT_AUTHOR_EMAIL": "143001551+Alaa91H@users.noreply.github.com",
            "GIT_COMMITTER_NAME": "Alaa",
            "GIT_COMMITTER_EMAIL": "143001551+Alaa91H@users.noreply.github.com",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
        }
    )
    full_env.update(env or {})
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        env=full_env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert result.returncode == 0, f"git {' '.join(args)} failed: {result.stderr}"
    return result.stdout.strip()


@pytest.mark.parametrize(
    ("tag", "version", "prerelease", "asset_base"),
    [
        ("v1.0.0", "1.0.0", None, "skills-v1.0.0"),
        ("v0.2.3", "0.2.3", None, "skills-v0.2.3"),
        ("v10.20.30", "10.20.30", None, "skills-v10.20.30"),
        ("v1.2.0-rc.1", "1.2.0-rc.1", "rc.1", "skills-v1.2.0-rc.1"),
        ("v2.0.0-beta", "2.0.0-beta", "beta", "skills-v2.0.0-beta"),
    ],
)
def test_parse_tag_accepts_valid_tags(
    tag: str, version: str, prerelease: str | None, asset_base: str
):
    parsed = rel.parse_tag(tag)
    assert parsed == rel.Version(tag=tag, version=version, prerelease=prerelease)
    assert parsed.asset_base == asset_base


@pytest.mark.parametrize(
    "tag",
    [
        "",
        "1.0.0",
        "V1.0.0",
        "v1",
        "v1.0",
        "v1.0.0.0",
        "v01.0.0",
        "v1.02.0",
        "v1.0.00",
        "v1.0.0-",
        "v1.0.0+build.1",
        "v1.0.0 ",
        " v1.0.0",
        "release-v1.0.0",
        "v1.0.0-rc.1/extra",
    ],
)
def test_parse_tag_rejects_invalid_tags(tag: str):
    with pytest.raises(rel.ReleaseError, match="invalid release tag"):
        rel.parse_tag(tag)


def test_changelog_section_extracts_exact_version():
    assert rel.changelog_section(CHANGELOG, "1.0.0") == (
        "### Added\n\n- Initial public release.\n\n- Second bullet."
    )
    assert rel.changelog_section(CHANGELOG, "1.2.0") == "### Added\n\n- Second release notes."
    assert rel.changelog_section(CHANGELOG, "1.2.0-rc.1") == (
        "### Added\n\n- Release candidate notes."
    )
    assert rel.changelog_section(CHANGELOG, "Unreleased") == "- Upcoming work."
    assert rel.changelog_section(CHANGELOG, "1.2.0") == rel.changelog_section(
        CHANGELOG.replace("\n", "\r\n"), "1.2.0"
    )

    without_links = "\n".join(line for line in CHANGELOG.splitlines() if not line.startswith("["))
    assert rel.changelog_section(without_links, "1.0.0") == (
        "### Added\n\n- Initial public release.\n\n- Second bullet."
    )

    trailing = "# Changelog\n\n## [3.0.0]\n\n- Final section without date.\n"
    assert rel.changelog_section(trailing, "3.0.0") == "- Final section without date."


def test_changelog_section_reports_missing_and_empty_sections():
    with pytest.raises(rel.ReleaseError, match="has no '## \\[9.9.9\\]' section"):
        rel.changelog_section(CHANGELOG, "9.9.9")

    empty = "# Changelog\n\n## [1.0.0] - 2026-12-27\n\n## [0.9.0] - 2026-12-01\n\n- Old.\n"
    with pytest.raises(rel.ReleaseError, match="section for 1.0.0 is empty"):
        rel.changelog_section(empty, "1.0.0")

    only_links = "# Changelog\n\n## [1.0.0] - 2026-12-27\n\n[1.0.0]: https://example.com\n"
    with pytest.raises(rel.ReleaseError, match="section for 1.0.0 is empty"):
        rel.changelog_section(only_links, "1.0.0")


def test_build_archive_layout_and_allowlist(tmp_path: Path):
    root = make_release_repo(tmp_path)
    archive_path, checksum_path = rel.build_archive(root, "v1.0.0", tmp_path / "out", mtime=MTIME)

    assert archive_path == tmp_path / "out" / "skills-v1.0.0.tar.gz"
    assert checksum_path == tmp_path / "out" / "skills-v1.0.0.tar.gz.sha256"
    archive_bytes = archive_path.read_bytes()
    digest = hashlib.sha256(archive_bytes).hexdigest()
    assert checksum_path.read_bytes() == f"{digest}  skills-v1.0.0.tar.gz\n".encode()
    # The gzip header must not leak the wall clock.
    assert int.from_bytes(archive_bytes[4:8], "little") == MTIME

    with tarfile.open(archive_path, "r:gz") as archive:
        members = archive.getmembers()
        names = [member.name for member in members]
        assert names == expected_members("skills-v1.0.0")
        assert names == sorted(names)
        for member in members:
            assert member.isfile()
            assert member.mtime == MTIME
            assert member.mode == 0o644
            assert member.uid == 0 and member.gid == 0
            assert member.uname == "" and member.gname == ""
        assert archive.extractfile("skills-v1.0.0/VERSION").read() == b"1.0.0\n"
        assert archive.extractfile("skills-v1.0.0/CHANGELOG.md").read() == CHANGELOG.encode("utf-8")
        assert archive.extractfile("skills-v1.0.0/skills/alpha/one/SKILL.md").read() == (
            b"---\nname: one\ndescription: One.\n---\n"
        )

    file_names = [name.split("/", 1)[1] for name in names]
    assert "VERSION" in file_names
    for excluded in (
        "AGENTS.md",
        "docs/SESSION_LOG.md",
        "tests/test_something.py",
        "scripts/release.py",
        "scripts/skills_sync.py",
        ".github/workflows/ci.yml",
        ".gitignore",
        "dist/old-artifact.tar.gz",
        "notes/todo.txt",
    ):
        assert excluded not in file_names


def test_build_archive_is_reproducible_and_honours_source_date_epoch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    root = make_release_repo(tmp_path)
    monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
    first_archive, first_checksum = rel.build_archive(root, "v1.0.0", tmp_path / "one", mtime=MTIME)
    second_archive, second_checksum = rel.build_archive(
        root, "v1.0.0", tmp_path / "two", mtime=MTIME
    )
    assert first_archive.read_bytes() == second_archive.read_bytes()
    assert first_checksum.read_bytes() == second_checksum.read_bytes()

    monkeypatch.setenv("SOURCE_DATE_EPOCH", str(MTIME))
    env_archive, _ = rel.build_archive(root, "v1.0.0", tmp_path / "three")
    assert env_archive.read_bytes() == first_archive.read_bytes()

    monkeypatch.setenv("SOURCE_DATE_EPOCH", "not-a-number")
    with pytest.raises(rel.ReleaseError, match="SOURCE_DATE_EPOCH must be an integer"):
        rel.resolve_mtime(root, "v1.0.0")
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "-5")
    with pytest.raises(rel.ReleaseError, match="SOURCE_DATE_EPOCH must not be negative"):
        rel.resolve_mtime(root, "v1.0.0")


def test_resolve_mtime_uses_tag_commit_time(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
    root = make_release_repo(tmp_path)
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    timestamp = "2026-12-27T10:00:00 +0000"
    git(
        root,
        "commit",
        "-q",
        "-m",
        "initial",
        env={"GIT_AUTHOR_DATE": timestamp, "GIT_COMMITTER_DATE": timestamp},
    )
    expected = int(dt.datetime(2026, 12, 27, 10, 0, tzinfo=dt.UTC).timestamp())
    assert rel.resolve_mtime(root, "HEAD") == expected

    git(root, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    assert rel.resolve_mtime(root, "v1.0.0") == expected
    assert rel.resolve_mtime(root, "v9.9.9") == 0

    archive_path, _ = rel.build_archive(root, "v1.0.0", tmp_path / "tagged")
    with tarfile.open(archive_path, "r:gz") as archive:
        assert all(member.mtime == expected for member in archive.getmembers())


def test_build_archive_supports_prerelease_tags(tmp_path: Path):
    root = make_release_repo(tmp_path)
    archive_path, checksum_path = rel.build_archive(
        root, "v1.2.0-rc.1", tmp_path / "out", mtime=MTIME
    )
    assert archive_path.name == "skills-v1.2.0-rc.1.tar.gz"
    assert checksum_path.name == "skills-v1.2.0-rc.1.tar.gz.sha256"
    assert checksum_path.read_text(encoding="utf-8").endswith("  skills-v1.2.0-rc.1.tar.gz\n")
    with tarfile.open(archive_path, "r:gz") as archive:
        assert archive.getnames() == expected_members("skills-v1.2.0-rc.1")
        assert archive.extractfile("skills-v1.2.0-rc.1/VERSION").read() == b"1.2.0-rc.1\n"


def test_build_archive_reports_invalid_inputs(tmp_path: Path):
    root = make_release_repo(tmp_path)
    out = tmp_path / "out"

    with pytest.raises(rel.ReleaseError, match="invalid release tag"):
        rel.build_archive(root, "1.0.0", out)
    with pytest.raises(rel.ReleaseError, match="has no '## \\[9.9.9\\]' section"):
        rel.build_archive(root, "v9.9.9", out)
    assert not out.exists()

    (root / "catalog.json").unlink()
    with pytest.raises(rel.ReleaseError, match="required release file is missing: catalog.json"):
        rel.build_archive(root, "v1.0.0", out, mtime=MTIME)

    other = make_release_repo(tmp_path / "second")
    shutil.rmtree(other / "skills")
    with pytest.raises(rel.ReleaseError, match="required release directory is missing: skills/"):
        rel.build_archive(other, "v1.0.0", out, mtime=MTIME)

    third = make_release_repo(tmp_path / "third")
    os.symlink("SKILL.md", third / "skills/alpha/one/link.md")
    with pytest.raises(
        rel.ReleaseError,
        match="symlinks are not allowed in release input: skills/alpha/one/link.md",
    ):
        rel.build_archive(third, "v1.0.0", out, mtime=MTIME)


def test_cli_build_and_notes(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = make_release_repo(tmp_path)
    out = tmp_path / "dist"

    assert (
        rel.main(
            [
                "build",
                "--tag",
                "v1.0.0",
                "--out",
                str(out),
                "--repo-root",
                str(root),
                "--mtime",
                str(MTIME),
            ]
        )
        == 0
    )
    captured = capsys.readouterr()
    assert f"Built {out / 'skills-v1.0.0.tar.gz'}" in captured.out
    assert "Checksum written to" in captured.out
    assert (out / "skills-v1.0.0.tar.gz").is_file()
    assert (out / "skills-v1.0.0.tar.gz.sha256").is_file()

    notes_path = out / "release-notes.md"
    assert (
        rel.main(["notes", "--tag", "v1.0.0", "--out", str(notes_path), "--repo-root", str(root)])
        == 0
    )
    captured = capsys.readouterr()
    assert f"Wrote release notes for v1.0.0 to {notes_path}" in captured.out
    assert notes_path.read_text(encoding="utf-8") == (
        "### Added\n\n- Initial public release.\n\n- Second bullet.\n"
    )

    assert rel.main(["build", "--tag", "bad", "--out", str(out), "--repo-root", str(root)]) == 1
    assert capsys.readouterr().err.startswith("error: invalid release tag")

    assert rel.main(["build", "--tag", "v9.9.9", "--out", str(out), "--repo-root", str(root)]) == 1
    assert "error: CHANGELOG.md has no '## [9.9.9]' section" in capsys.readouterr().err

    assert (
        rel.main(
            [
                "build",
                "--tag",
                "v1.0.0",
                "--out",
                str(out),
                "--repo-root",
                str(root),
                "--mtime",
                "-1",
            ]
        )
        == 1
    )
    assert "error: --mtime must not be negative" in capsys.readouterr().err

    assert (
        rel.main(["notes", "--tag", "v9.9.9", "--out", str(notes_path), "--repo-root", str(root)])
        == 1
    )
    assert "error: CHANGELOG.md has no '## [9.9.9]' section" in capsys.readouterr().err

    empty_root = tmp_path / "empty"
    empty_root.mkdir()
    assert (
        rel.main(
            ["notes", "--tag", "v1.0.0", "--out", str(notes_path), "--repo-root", str(empty_root)]
        )
        == 1
    )
    assert "error: CHANGELOG.md is missing" in capsys.readouterr().err


def test_default_repo_root_points_at_repository():
    root = rel.default_repo_root()
    assert (root / "scripts" / "release.py").is_file()
    assert (root / "sources.json").is_file()

#!/usr/bin/env python3
"""Build release assets and release notes.

The release version is derived exclusively from the git tag (vX.Y.Z), never from
a constant in the repository. The build archives an explicit allowlist of files,
so maintainer-local notes and development tooling never ship in a release.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import os
import re
import subprocess
import sys
import tarfile
from dataclasses import dataclass
from pathlib import Path

TAG_PATTERN = re.compile(
    r"^v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z][0-9A-Za-z.-]*))?$"
)
CHANGELOG_HEADING = re.compile(
    r"^## \[(?P<version>[^\]]+)\](?:\s+-\s+(?P<date>\d{4}-\d{2}-\d{2}))?\s*$"
)
LINK_REFERENCE = re.compile(r"^\[[^\]]+\]:\s+\S+")

ARCHIVE_FILES = (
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
)
ARCHIVE_DIRS = ("skills",)


class ReleaseError(RuntimeError):
    """Raised when release inputs are invalid."""


@dataclass(frozen=True)
class Version:
    tag: str
    version: str
    prerelease: str | None

    @property
    def asset_base(self) -> str:
        return f"skills-{self.tag}"


def parse_tag(tag: str) -> Version:
    """Parse a release tag such as v1.2.3 or v2.0.0-rc.1."""
    match = TAG_PATTERN.fullmatch(tag)
    if match is None:
        raise ReleaseError(
            f"invalid release tag {tag!r}; expected vMAJOR.MINOR.PATCH with an optional -PRERELEASE suffix"
        )
    return Version(tag=tag, version=tag[1:], prerelease=match.group(4))


def changelog_section(changelog_text: str, version: str) -> str:
    """Return the body of the CHANGELOG section for a version, without its heading."""
    lines = changelog_text.replace("\r\n", "\n").split("\n")
    start: int | None = None
    for index, line in enumerate(lines):
        match = CHANGELOG_HEADING.match(line)
        if match and match.group("version") == version:
            start = index
            break
    if start is None:
        raise ReleaseError(f"CHANGELOG.md has no '## [{version}]' section")

    end = len(lines)
    for index in range(start + 1, len(lines)):
        line = lines[index]
        if line.startswith("## ") or LINK_REFERENCE.match(line):
            end = index
            break
    body = "\n".join(lines[start + 1 : end]).strip()
    if not body:
        raise ReleaseError(f"CHANGELOG.md section for {version} is empty")
    return body


def resolve_mtime(repo_root: Path, tag: str) -> int:
    """Resolve a reproducible archive timestamp from the tag's commit or SOURCE_DATE_EPOCH."""
    override = os.environ.get("SOURCE_DATE_EPOCH", "").strip()
    if override:
        try:
            value = int(override)
        except ValueError as exc:
            raise ReleaseError("SOURCE_DATE_EPOCH must be an integer") from exc
        if value < 0:
            raise ReleaseError("SOURCE_DATE_EPOCH must not be negative")
        return value
    try:
        result = subprocess.run(
            ["git", "-C", str(repo_root), "log", "-1", "--format=%ct", f"{tag}^{{commit}}"],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return 0
    if result.returncode == 0 and result.stdout.strip().isdigit():
        return int(result.stdout.strip())
    return 0


def _archive_entries(
    repo_root: Path, version: Version
) -> list[tuple[str, Path | None, bytes | None]]:
    entries: list[tuple[str, Path | None, bytes | None]] = [
        ("VERSION", None, (version.version + "\n").encode("utf-8"))
    ]
    for rel_path in ARCHIVE_FILES:
        path = repo_root / rel_path
        if not path.is_file() or path.is_symlink():
            raise ReleaseError(f"required release file is missing: {rel_path}")
        entries.append((rel_path, path, None))
    for dirname in ARCHIVE_DIRS:
        root = repo_root / dirname
        if not root.is_dir() or root.is_symlink():
            raise ReleaseError(f"required release directory is missing: {dirname}/")
        for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
            current = Path(dirpath)
            dirnames[:] = sorted(name for name in dirnames if not (current / name).is_symlink())
            for name in sorted(filenames):
                path = current / name
                rel = path.relative_to(repo_root).as_posix()
                if path.is_symlink():
                    raise ReleaseError(f"symlinks are not allowed in release input: {rel}")
                if not path.is_file():
                    raise ReleaseError(f"unsupported file type in release input: {rel}")
                entries.append((rel, path, None))
    entries.sort(key=lambda item: item[0])
    return entries


def build_archive(
    repo_root: Path, tag: str, out_dir: Path, mtime: int | None = None
) -> tuple[Path, Path]:
    """Create skills-<tag>.tar.gz and its .sha256 checksum file."""
    version = parse_tag(tag)
    changelog_path = repo_root / "CHANGELOG.md"
    if not changelog_path.is_file():
        raise ReleaseError("CHANGELOG.md is missing")
    changelog_section(changelog_path.read_text(encoding="utf-8"), version.version)

    entries = _archive_entries(repo_root, version)
    prefix = version.asset_base
    if mtime is None:
        mtime = resolve_mtime(repo_root, tag)

    tar_buffer = io.BytesIO()
    with tarfile.open(fileobj=tar_buffer, mode="w", format=tarfile.PAX_FORMAT) as archive:
        for rel_path, source_path, inline_data in entries:
            payload = inline_data if source_path is None else source_path.read_bytes()
            assert payload is not None
            info = tarfile.TarInfo(name=f"{prefix}/{rel_path}")
            info.size = len(payload)
            info.mtime = mtime
            info.mode = 0o644
            info.uid = 0
            info.gid = 0
            info.uname = ""
            info.gname = ""
            archive.addfile(info, io.BytesIO(payload))

    out_dir.mkdir(parents=True, exist_ok=True)
    archive_path = out_dir / f"{prefix}.tar.gz"
    with (
        archive_path.open("wb") as raw,
        gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=mtime, compresslevel=9) as stream,
    ):
        stream.write(tar_buffer.getvalue())

    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    checksum_path = out_dir / f"{prefix}.tar.gz.sha256"
    checksum_path.write_bytes(f"{digest}  {archive_path.name}\n".encode())
    return archive_path, checksum_path


def default_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="release.py",
        description="Build release archives and notes with the version derived from a git tag.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser = subparsers.add_parser("build", help="build the release archive and checksum")
    build_parser.add_argument("--tag", required=True, help="release tag, for example v1.0.0")
    build_parser.add_argument("--out", type=Path, default=Path("dist"), help="output directory")
    build_parser.add_argument("--repo-root", type=Path, default=None, help="repository root")
    build_parser.add_argument(
        "--mtime",
        type=int,
        default=None,
        help="override the archive timestamp (defaults to SOURCE_DATE_EPOCH or the tag commit time)",
    )

    notes_parser = subparsers.add_parser("notes", help="write release notes from CHANGELOG.md")
    notes_parser.add_argument("--tag", required=True, help="release tag, for example v1.0.0")
    notes_parser.add_argument("--out", type=Path, required=True, help="output markdown file")
    notes_parser.add_argument("--repo-root", type=Path, default=None, help="repository root")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    repo_root = (args.repo_root or default_repo_root()).resolve()
    out_dir = args.out if args.out.is_absolute() else (Path.cwd() / args.out)

    try:
        version = parse_tag(args.tag)
        changelog_path = repo_root / "CHANGELOG.md"
        if not changelog_path.is_file():
            raise ReleaseError("CHANGELOG.md is missing")
        notes = changelog_section(changelog_path.read_text(encoding="utf-8"), version.version)

        if args.command == "notes":
            output_path = args.out if args.out.is_absolute() else (Path.cwd() / args.out)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_bytes((notes + "\n").encode("utf-8"))
            print(f"Wrote release notes for {version.tag} to {output_path}")
            return 0

        if args.mtime is not None and args.mtime < 0:
            raise ReleaseError("--mtime must not be negative")
        archive_path, checksum_path = build_archive(repo_root, version.tag, out_dir, args.mtime)
        print(f"Built {archive_path} ({archive_path.stat().st_size:,} bytes)")
        print(f"Checksum written to {checksum_path}")
        return 0
    except ReleaseError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

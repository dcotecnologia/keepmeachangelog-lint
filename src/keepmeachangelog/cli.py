from __future__ import annotations

import argparse
import json
import os
import sys
import tomllib
from dataclasses import replace
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _dist_version
from pathlib import Path

from .linter import Config, format_text, lint


def load_config(path: Path) -> Config:
    """Load a TOML file; keys may be top-level or under
    [tool.keepmeachangelog]."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    data = data.get("tool", {}).get("keepmeachangelog", data)
    known = {
        "title",
        "sections",
        "require-links",
        "allow-empty-sections",
        "validation-depth",
        "repo-url",
        "tag-prefix",
        "version",
        "version-from",
    }
    if unknown := set(data) - known:
        raise ValueError(f"unknown option(s): {', '.join(sorted(unknown))}")
    base = Config()
    return Config(
        title=data.get("title", base.title),
        sections=frozenset(data.get("sections", base.sections)),
        require_links=data.get("require-links", base.require_links),
        allow_empty_sections=data.get(
            "allow-empty-sections", base.allow_empty_sections
        ),
        validation_depth=data.get("validation-depth", base.validation_depth),
        repo_url=data.get("repo-url", base.repo_url),
        tag_prefix=data.get("tag-prefix", base.tag_prefix),
        version=_version_from(data["version-from"])
        if "version-from" in data
        else data.get("version", base.version),
    )


def _version_from(path: str) -> str:
    """Read the version from a package.json (".json") or a pyproject.toml."""
    text = Path(path).read_text(encoding="utf-8")
    if Path(path).suffix == ".json":
        return json.loads(text)["version"]
    return tomllib.loads(text)["project"]["version"]


def _escape(message: str) -> str:
    """Escape a message for a GitHub workflow command."""
    return message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def _installed_version() -> str:
    """Return the installed version, or the one the npm wrapper passes in."""
    try:
        return _dist_version("keepmeachangelog")
    except PackageNotFoundError:
        return os.environ.get("KEEPMEACHANGELOG_VERSION", "unknown")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="keepmeachangelog",
        description="Lint CHANGELOG files (Keep a Changelog 1.1.0). "
        "FILES may be files or directories (CHANGELOG.md inside); default CHANGELOG.md. "
        "Subcommands: 'version' prints the version, 'help' prints this help.",
    )
    p.add_argument("files", nargs="*", default=["CHANGELOG.md"])
    p.add_argument("--config", type=Path, help="TOML config file")
    p.add_argument(
        "--validation-depth",
        type=int,
        metavar="N",
        help="only validate the latest N versions (default: all)",
    )
    p.add_argument("--version", help="require a changelog entry for this version")
    p.add_argument(
        "--version-from",
        metavar="FILE",
        help="like --version, read from a pyproject.toml ([project].version) "
        "or a package.json (version)",
    )
    p.add_argument(
        "--fix",
        action="store_true",
        help="rewrite files in canonical format (spacing, section names, links)",
    )
    p.add_argument(
        "--format",
        choices=("text", "github"),
        default="text",
        help="how problems are printed: 'text' (default) or 'github' "
        "(workflow annotations, shown inline on pull requests)",
    )
    args = p.parse_args(argv)
    if len(args.files) == 1 and not Path(args.files[0]).exists():
        if args.files[0] == "version":
            print(_installed_version())
            return 0
        if args.files[0] == "help":
            p.print_help()
            return 0
    try:
        config = load_config(args.config) if args.config else Config()
        if args.version_from:
            config = replace(config, version=_version_from(args.version_from))
        if args.version:
            config = replace(config, version=args.version)
        if args.validation_depth is not None:
            config = replace(config, validation_depth=args.validation_depth)
    except (OSError, ValueError, KeyError) as e:  # TOMLDecodeError is a ValueError
        print(
            f"{args.config or args.version_from}: invalid config: {e!r}",
            file=sys.stderr,
        )
        return 2
    rc = 0
    for f in args.files:
        path = Path(f)
        if path.is_dir():
            path = path / "CHANGELOG.md"
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            print(f"{path}: cannot read: {e}", file=sys.stderr)
            rc = 1
            continue
        if args.fix:
            fixed = format_text(text, config)
            if fixed != text:
                path.write_text(fixed, encoding="utf-8")
                print(f"{f}: fixed")
                text = fixed
        problems = lint(text, config)
        for prob in problems:
            if args.format == "github":
                print(f"::error file={path},line={prob.line}::{_escape(prob.message)}")
            else:
                print(f"{f}:{prob.line}: {prob.message}")
        if problems:
            rc = 1
        else:
            print(f"{path}: OK (Keep a Changelog 1.1.0)")
    return rc


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())

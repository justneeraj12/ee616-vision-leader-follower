#!/usr/bin/env python3
"""Validate local Markdown links in the curated project documentation."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
SEARCH_ROOTS = (
    ROOT / "README.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / "CHANGELOG.md",
    ROOT / "docs",
    ROOT / "deliverables",
    ROOT / "final_report",
    ROOT / "final_presentation",
    ROOT / "work" / "ros2_ws" / "README.md",
)
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def markdown_files(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    return sorted(path.rglob("*.md"))


def main() -> int:
    sources: list[Path] = []
    for search_root in SEARCH_ROOTS:
        sources.extend(markdown_files(search_root))

    failures: list[str] = []
    checked = 0
    for source in sources:
        text = source.read_text(encoding="utf-8")
        for raw in LINK.findall(text):
            target = raw.strip().strip("<>").split("#", 1)[0].split("?", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (source.parent / unquote(target)).resolve()
            checked += 1
            if not resolved.exists():
                failures.append(
                    f"{source.relative_to(ROOT)} -> {target}"
                )

    if failures:
        print("Missing local Markdown targets:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Validated {checked} local links across {len(sources)} Markdown files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

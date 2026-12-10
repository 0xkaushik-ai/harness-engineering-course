#!/usr/bin/env python3
"""Fail if any relative Markdown link points to a missing file or heading."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors(md: Path) -> set[str]:
    return {slug(m.group(1)) for m in re.finditer(r"^#+\s+(.*)$", md.read_text(), re.M)}


def main() -> int:
    broken = []
    files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and ".venv" not in p.parts]
    for md in files:
        text = re.sub(r"```.*?```", "", md.read_text(), flags=re.S)  # skip code blocks
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target):  # http:, mailto:, ...
                continue
            path, _, frag = target.partition("#")
            dest = (md.parent / path).resolve() if path else md
            if not dest.exists():
                broken.append(f"{md.relative_to(ROOT)} -> {target} (missing file)")
            elif frag and dest.suffix == ".md" and frag not in anchors(dest):
                broken.append(f"{md.relative_to(ROOT)} -> {target} (missing heading)")
    for b in broken:
        print("BROKEN:", b)
    print(f"Checked {len(files)} files: {len(broken)} broken links")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())

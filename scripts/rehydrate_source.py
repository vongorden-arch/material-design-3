#!/usr/bin/env python3
"""Expand the gzipped official source models in raw/source into raw/_work.

After running this, build_tokens.py / build_archive.py / build_tables.py can
reproduce the normalized artifacts without touching the network.
"""
from __future__ import annotations

import gzip
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "raw" / "source"
WORK = ROOT / "raw" / "_work"


def expand(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(src, "rb") as fi, open(dest, "wb") as fo:
        shutil.copyfileobj(fi, fo)


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"missing {SOURCE}; this skill archive is incomplete")
    WORK.mkdir(parents=True, exist_ok=True)
    count = 0
    for sub in ("content", "dsdb", "extra_content"):
        for src in sorted((SOURCE / sub).glob("*.gz")):
            expand(src, WORK / sub / src.name[:-3])
            count += 1
    for src in sorted(SOURCE.glob("*.gz")):
        expand(src, WORK / src.name[:-3])
        count += 1
    for name in ("get_started.md", "extra_manifest.json"):
        src = SOURCE / name
        if src.exists():
            shutil.copy2(src, WORK / name)
    print(f"rehydrated {count} gzipped files into {WORK}")


if __name__ == "__main__":
    main()

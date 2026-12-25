#!/usr/bin/env python3
"""Tiny offline full-text lookup across the Chinese references and official archive."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser(description="Search the local Material Design 3 skill.")
    ap.add_argument("query", nargs="+", help="keywords; all terms should occur on the same line or file")
    ap.add_argument("--scope", choices=["all", "references", "components", "raw", "both"], default="both")
    ap.add_argument("--limit", type=int, default=12)
    ap.add_argument("--context", type=int, default=0)
    args = ap.parse_args()
    terms = [t.lower() for t in args.query]
    if args.scope == "references":
        files = list((ROOT / "references").rglob("*.md"))
    elif args.scope == "components":
        files = list((ROOT / "references" / "components").glob("*.md"))
    elif args.scope == "raw":
        files = list((ROOT / "raw" / "official-en").rglob("*.md"))
    else:
        files = list((ROOT / "references").rglob("*.md")) + list((ROOT / "raw" / "official-en").rglob("*.md"))
    results = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except Exception:
            continue
        rel = path.relative_to(ROOT).as_posix()
        lines = text.splitlines()
        title = next((ln[2:].strip() for ln in lines if ln.startswith("# ")), path.stem)
        filename = path.stem.lower()
        score = 0
        if all(t in filename or t in rel.lower() for t in terms):
            score += 20
        if all(t in title.lower() for t in terms):
            score += 10
        matches = []
        whole = text.lower()
        if all(t in whole for t in terms):
            score += 3
        for i, ln in enumerate(lines):
            low = ln.lower()
            if all(t in low for t in terms):
                score += 2
                matches.append((i, ln.strip()[:240]))
        if score == 0:
            continue
        results.append((score, rel, title, matches))
    results.sort(key=lambda r: (-r[0], r[1]))
    if not results:
        print("No matches. Try shorter keywords, e.g. '按钮', 'progress', 'layout breakpoint'.")
        return
    for score, rel, title, matches in results[: args.limit]:
        print(f"\n[{score:>2}] {title}\n     {rel}")
        for i, line in matches[:3]:
            if args.context:
                print("     ...")
            print(f"     L{i+1}: {line}")
    print(f"\n{len(results)} matching files; showing {min(args.limit, len(results))}.")


if __name__ == "__main__":
    main()

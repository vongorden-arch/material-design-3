#!/usr/bin/env python3
"""Validate archive completeness, local links, token data, and starter assets."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
WARNINGS: list[str] = []

EXPECTED_COMPONENTS = {
    "buttons", "button-groups", "floating-action-button", "extended-fab", "fab-menu",
    "icon-buttons", "segmented-buttons", "split-button", "toolbars", "app-bars",
    "checkbox", "radio-button", "switch", "sliders", "chips", "text-fields", "scroll-fields", "search",
    "lists", "tabs", "navigation-bar", "navigation-rail", "navigation-drawer", "menus", "date-pickers", "time-pickers",
    "cards", "carousel", "dialogs", "bottom-sheets", "side-sheets", "snackbar", "loading-indicator",
    "progress-indicators", "tooltips", "badges", "divider",
}


def check(cond: bool, msg: str) -> None:
    if not cond:
        ERRORS.append(msg)


def check_links(md: Path, root: Path) -> int:
    text = md.read_text(encoding="utf-8")
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    count = 0
    for match in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text):
        target = match.group(1).strip().strip("<>").split(" ")[0]
        if (not target or target.startswith(("http://", "https://", "mailto:", "#", "/", "data:", "javascript:"))
                or "{" in target or "..." in target):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        target = target.replace("%20", " ")
        resolved = (md.parent / target).resolve()
        count += 1
        if not resolved.exists():
            ERRORS.append(f"broken local link in {md.relative_to(root)}: {target}")
    return count


def main() -> int:
    required = [
        "SKILL.md", "README.md", "references/00-quickstart.md", "references/01-foundations.md",
        "references/02-accessibility-interaction.md", "references/03-content-writing.md",
        "references/04-color.md", "references/05-typography.md", "references/06-shape-motion.md",
        "references/07-layout-adaptive.md", "references/08-elevation-spacing-icons.md",
        "references/09-web-implementation.md", "references/10-devices-and-beyond.md",
        "references/components/index.md", "raw/official-en/index.md",
        "data/tables/index.md", "data/tables/component-status.json", "data/tables/token-index.json",
        "starter/index.html", "starter/css/tokens.css", "starter/css/app.css", "starter/js/app.js",
        "scripts/rehydrate_source.py", "scripts/download_media.py",
    ]
    for rel in required:
        check((ROOT / rel).exists(), f"missing required file: {rel}")

    # Frontmatter contract
    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---\n", skill_text, re.S)
    check(bool(fm), "SKILL.md must start with YAML frontmatter")
    if fm:
        front = fm.group(1)
        name_m = re.search(r"^name:\s*(.+)$", front, re.M)
        desc_m = re.search(r"^description:\s*(.*)$", front, re.M)
        check(bool(name_m and name_m.group(1).strip() == "material-design-3"), "frontmatter name must be material-design-3")
        check(bool(desc_m and desc_m.group(1).strip().startswith('"Use when')), "description must start with Use when")
        if desc_m:
            desc = desc_m.group(1).strip().strip('"')
            check(len(desc) <= 1024, f"description is too long: {len(desc)}")
            print(f"skill description length: {len(desc)} chars")

    # Components
    comp_dir = ROOT / "references" / "components"
    present = {p.stem for p in comp_dir.glob("*.md")} - {"index"}
    check(EXPECTED_COMPONENTS <= present, f"missing component references: {sorted(EXPECTED_COMPONENTS - present)}")
    for slug in EXPECTED_COMPONENTS:
        p = comp_dir / f"{slug}.md"
        if p.exists():
            t = p.read_text(encoding="utf-8")
            check(t.startswith("---\n"), f"component reference lacks frontmatter: {p.name}")
            check(t.count("\n## ") >= 6, f"component reference too thin: {p.name}")

    # Archived source core pages and compressed source
    official = ROOT / "raw" / "official-en"
    core_pages = [p for p in official.rglob("*.md") if not any(part in {"blog", "articles"} for part in p.parts)]
    check(len(core_pages) >= 91, f"expected at least 91 core Markdown pages, got {len(core_pages)}")
    source = ROOT / "raw" / "source"
    for nm in ("routes.json.gz", "sitemap.xml.gz", "get_started.md", "extra_manifest.json.gz"):
        check((source / nm).exists(), f"missing raw/source/{nm}")
    check(len(list((source / "content").glob("*.json.gz"))) >= 90, "raw/source/content has fewer than 90 models")
    check(len(list((source / "dsdb").glob("*.json.gz"))) >= 79, "raw/source/dsdb has fewer than 79 tables")
    extras = list((official / "blog").glob("*.md")) + list((official / "articles").glob("*.md"))
    print(f"core archived pages: {len(core_pages)}; blog/article pages: {len(extras)}")

    # JSON parse checks
    for p in (ROOT / "data" / "tokens").glob("*.json"):
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            ERRORS.append(f"invalid JSON {p.relative_to(ROOT)}: {exc}")
    for p in ("component-status.json", "token-index.json"):
        try:
            json.loads((ROOT / "data" / "tables" / p).read_text(encoding="utf-8"))
        except Exception as exc:
            ERRORS.append(f"invalid JSON data/tables/{p}: {exc}")
    color = json.loads((ROOT / "data" / "tokens" / "color-baseline.json").read_text(encoding="utf-8"))
    check(len(color.get("light", {})) >= 45 and len(color.get("dark", {})) >= 45, "baseline color roles incomplete")
    typo = json.loads((ROOT / "data" / "tokens" / "typography.json").read_text(encoding="utf-8"))
    check(all(len(typo.get(k, {})) == 15 for k in ("baseline", "emphasized")), "typography must have 15+15 styles")
    css = (ROOT / "starter" / "css" / "tokens.css").read_text(encoding="utf-8")
    check(len(set(re.findall(r"--md-sys-color-[a-z0-9-]+(?=:)", css))) >= 45, "tokens.css has too few color roles")
    check(".md-baseline-display-large" in css and ".md-emphasized-display-large" in css, "typography utility classes missing")

    # Local links in authored docs
    link_count = 0
    docs = [ROOT / "SKILL.md", ROOT / "README.md", *sorted((ROOT / "references").rglob("*.md")), ROOT / "data/tables/index.md"]
    for md in docs:
        link_count += check_links(md, ROOT)
    # Local links in raw pages (remote images are allowed until/if downloaded).
    raw_link_count = 0
    for md in core_pages:
        if md.name in {"index.md", "extras-index.md"}:
            continue
        raw_link_count += check_links(md, ROOT)
    print(f"checked local links: authored={link_count}, raw core={raw_link_count}")

    # Starter offline assets
    html = (ROOT / "starter" / "index.html").read_text(encoding="utf-8")
    for ref in re.findall(r'(?:href|src)="([^"]+)"', html):
        if ref.startswith(("#", "http://", "https://", "data:")):
            continue
        target = (ROOT / "starter" / ref).resolve()
        check(target.exists(), f"starter references missing local asset: {ref}")
    for ext in ("starter/index.html", "starter/css/tokens.css", "starter/css/app.css", "starter/js/app.js"):
        t = (ROOT / ext).read_text(encoding="utf-8")
        # CSS url(...) or HTML/JS external fetch references.
        check(not re.search(r'https?://', t), f"starter file contains external URL: {ext}")
    print("starter local external-URL check: pass" if not any("external URL" in e for e in ERRORS) else "starter URL check failed")

    images = list((ROOT / "assets" / "images").glob("*")) if (ROOT / "assets" / "images").exists() else []
    videos = list((ROOT / "assets" / "videos").glob("*")) if (ROOT / "assets" / "videos").exists() else []
    image_bytes = sum(p.stat().st_size for p in images if p.is_file())
    video_bytes = sum(p.stat().st_size for p in videos if p.is_file())
    print(f"assets: {len(images)} images ({image_bytes/1024/1024:.1f} MB), {len(videos)} videos ({video_bytes/1024/1024:.1f} MB)")
    if (ROOT / "assets" / "download-report.json").exists():
        report = json.loads((ROOT / "assets" / "download-report.json").read_text(encoding="utf-8"))
        if report.get("failures"):
            WARNINGS.append(f"media download report has {len(report['failures'])} failures")
    total_bytes = sum(p.stat().st_size for p in ROOT.rglob("*") if p.is_file())
    print(f"skill size: {total_bytes/1024/1024:.1f} MB")
    if WARNINGS:
        print("WARNINGS:")
        for w in WARNINGS:
            print(" -", w)
    if ERRORS:
        print(f"FAILED with {len(ERRORS)} error(s):")
        for e in ERRORS[:80]:
            print(" -", e)
        return 1
    print("VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())

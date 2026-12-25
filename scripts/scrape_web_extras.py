#!/usr/bin/env python3
"""Archive the official site's companion pages (get-started, blog, standalone articles).

The core design/style/component pages are archived from DSM JSON by build_archive.py.
These extra pages are rendered with installed Chrome because several are bespoke
Angular pages. For articles with a DSM model, the model is also saved and converted
to readable Markdown.

Requires: playwright, requests, beautifulsoup4, markdownify, plus Chrome installed.
Usage:
    python scripts/scrape_web_extras.py --research <dir> --workers 5
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

import requests
from playwright.async_api import async_playwright

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from build_archive import clean_inline, html_to_md, plain  # noqa: E402

ROOT = SCRIPTS.parent
BASE = "https://m3.material.io"


def select_targets(sitemap: Path) -> list[str]:
    targets = {"get-started"}
    if not sitemap.exists():
        return sorted(targets)
    tree = ET.parse(sitemap)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for loc in tree.findall(".//s:loc", ns):
        path = urlparse(loc.text or "").path.strip("/")
        if not path or path in {"search.html"}:
            continue
        if path.startswith("blog/"):
            if path != "blog/search.html":
                targets.add(path)
        elif path == "blog":
            # The blog landing page is one of the 90 core DSM models.
            continue
        elif not re.match(r"^(foundations|styles|components|develop)(/|$)", path):
            targets.add(path)
    return sorted(targets)


def model_to_markdown(data: dict, path: str, url: str) -> str:
    title = data.get("headerTitle") or data.get("title") or path.split("/")[-1]
    lines = [f"# {title}", "", f"> 来源：{url} ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 浏览器/DSM 模型存档（官方英文原文）", ""]
    if data.get("description"):
        lines += [clean_inline(data["description"]), ""]
    tabs = []
    for section in data.get("sections", []):
        name = section.get("name") or "Content"
        tabs.append(name)
        if len(data.get("sections", [])) > 1:
            lines += [f"## {name}", ""]
        for block in section.get("contentBlocks", []):
            for chunk in block.get("contentChunks", []):
                typ = chunk.get("contentChunkType") or ""
                md = ""
                if typ == "TEXT" or (chunk.get("htmlValue") and typ not in {"IMAGE", "VIDEO", "RESOURCE"}):
                    md = html_to_md(chunk.get("htmlValue") or "")
                elif typ == "IMAGE":
                    alt = clean_inline(chunk.get("altText") or "")
                    cap = plain(chunk.get("footer"))
                    img = chunk.get("imageUrlFife") or chunk.get("imageUrl")
                    if img:
                        md = f"![{alt or cap or 'Material Design illustration'}]({img})"
                        if cap:
                            md += f"\n\n*{cap}*"
                        if alt and alt not in cap:
                            md += f"\n\n> 图像说明：{alt}"
                elif typ == "VIDEO":
                    alt = clean_inline(chunk.get("altText") or "")
                    cap = plain(chunk.get("footer"))
                    vurl = chunk.get("videoUrl")
                    if vurl:
                        md = f"[▶ 观看视频：{cap or alt or 'Material Design animation'}]({vurl})"
                if md:
                    lines += [md, ""]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


async def scrape_page(context, path: str, research: Path, out_root: Path, sem: asyncio.Semaphore) -> dict:
    # Newer standalone articles appear in the sitemap without /blog but are
    # served at /blog/<slug>; the bare path is an Angular 404.
    url = (f"{BASE}/{path}" if path == "get-started" or path.startswith("blog/")
           else f"{BASE}/blog/{path}")
    captured: list[str] = []
    rel = (f"{path}.md" if path.startswith("blog/")
           else "get-started.md" if path == "get-started"
           else f"blog/{path}.md")
    dest = out_root / "raw/official-en" / rel
    if dest.exists() and dest.stat().st_size > 200:
        first = next((ln[2:].strip() for ln in dest.read_text(encoding="utf-8").splitlines() if ln.startswith("# ")), path)
        return {"path": path, "ok": True, "file": f"raw/official-en/{rel}", "title": first, "method": "cached", "chars": dest.stat().st_size}
    async with sem:
        page = await context.new_page()
        page.set_default_timeout(7000)

        def on_response(resp):
            if "/_dsm/content/m3/" in resp.url and resp.url.endswith(".json"):
                captured.append(resp.url)

        page.on("response", on_response)
        try:
            await page.goto(url, wait_until="domcontentloaded", timeout=22000)
            # Angular renders these pages client-side. A bounded wait is faster
            # and more predictable than waiting on optional selectors (some blog
            # layouts never expose h1, and some DSM responses arrive after paint).
            await page.wait_for_timeout(2100)
        except Exception as exc:
            await page.close()
            return {"path": path, "ok": False, "error": str(exc)[:160]}
        try:
            if captured:
                model_url = captured[-1]
                resp = requests.get(model_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=40)
                resp.raise_for_status()
                data = resp.json()
                safe = path.replace("/", "__")
                extra_dir = research / "extra_content"
                extra_dir.mkdir(parents=True, exist_ok=True)
                (extra_dir / f"{safe}.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                md = model_to_markdown(data, path, url)
                title = data.get("headerTitle") or data.get("title") or path
                method = "dsm-model"
            else:
                # Bespoke pages without a DSM response may need a little longer.
                await page.wait_for_timeout(1000)
                text = await page.locator("main").inner_text()
                title = ""
                try:
                    title = clean_inline(await page.locator("main h1").first.inner_text())
                except Exception:
                    pass
                # Strip repeated UI affordances from innerText.
                noise = {"link", "Copy link", "Share on", "Pause Video", "Play Video"}
                lines = [ln.rstrip() for ln in text.splitlines() if ln.strip() and ln.strip() not in noise]
                if path == "get-started":
                    md_lines = lines
                else:
                    md_lines = [f"# {title or path}", "", f"> 来源：{url} ｜ 由浏览器渲染存档。", ""] + lines
                md = "\n".join(md_lines).strip() + "\n"
                method = "rendered-text"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(md, encoding="utf-8")
            return {"path": path, "ok": True, "file": f"raw/official-en/{rel}", "title": title, "method": method, "chars": len(md)}
        except Exception as exc:
            return {"path": path, "ok": False, "error": str(exc)[:180]}
        finally:
            await page.close()


async def main_async(args):
    research = Path(args.research)
    out_root = Path(args.out)
    targets = select_targets(research / "sitemap.xml")
    if args.limit:
        targets = targets[: args.limit]
    print(f"extra targets: {len(targets)}", flush=True)
    sem = asyncio.Semaphore(args.workers)
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True, args=["--no-sandbox"])
        context = await browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US")
        tasks = [asyncio.create_task(scrape_page(context, path, research, out_root, sem)) for path in targets]
        for i, task in enumerate(asyncio.as_completed(tasks), 1):
            result = await task
            results.append(result)
            if i % 12 == 0 or i == len(tasks):
                print(f"extra pages: {i}/{len(tasks)} ok={sum(r['ok'] for r in results)}", flush=True)
        await browser.close()
    results.sort(key=lambda r: r["path"])
    (research / "extra_manifest.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = [r for r in results if r["ok"]]
    # Append an index for the extra pages.
    lines = ["# 官方博客与专题文章归档", "", "本目录保存 sitemap 中 `blog/*` 与独立专题文章；核心规范见上级 `official-en/index.md`。", "",
             "| 路由 | 标题 | 抓取方式 | 文件 |", "| --- | --- | --- | --- |"]
    for r in ok:
        rel = Path(r["file"]).relative_to("raw/official-en").as_posix()
        if rel in {"get-started.md", "index.md"}:
            continue
        lines.append(f"| `{r['path']}` | {str(r['title']).replace('|', '\\|')} | {r['method']} | [{rel}]({rel}) |")
    (out_root / "raw/official-en/extras-index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"done: ok={len(ok)} failed={len(results)-len(ok)}")
    for r in results:
        if not r["ok"]:
            print("FAILED", r)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=str(ROOT / "raw" / "_work"))
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--limit", type=int, default=0)
    asyncio.run(main_async(ap.parse_args()))

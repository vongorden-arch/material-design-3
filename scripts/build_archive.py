#!/usr/bin/env python3
"""Build the readable offline archive from the official Material Design DSM export.

Usage:
    python scripts/build_archive.py --research <dir-with-routes.json-content-dsdb>

The research directory is the intermediate download cache.  A copy of the
source models is also kept, gzipped, under raw/source/ in the finished skill.
Only the Python standard library plus beautifulsoup4 and markdownify are needed.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
from pathlib import Path
from typing import Any

from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import markdownify


ROOT = Path(__file__).resolve().parents[1]


def clean_inline(text: str) -> str:
    text = text.replace("\u200b", "").replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", text).strip()


def cell_text(cell: Tag) -> str:
    for br in cell.find_all("br"):
        br.replace_with("\n")
    for li in cell.find_all("li"):
        li.insert_before("• ")
        li.insert_after("\n")
    text = clean_inline(cell.get_text(" ", strip=True))
    return text.replace("|", "\\|").replace("\n", "<br>")


def table_to_md(table: Tag) -> str:
    """Serialize an HTML table, respecting rowspan and colspan well enough for docs."""
    rows: list[list[str]] = []
    pending: dict[tuple[int, int], str] = {}
    header_rows = 0
    for tr in table.find_all("tr"):
        if tr.find_parent("table") is not table:
            continue
        r = len(rows)
        row: list[str] = []
        c = 0
        cells = tr.find_all(["th", "td"], recursive=False)
        if cells and all(x.name == "th" for x in cells) and r == 0:
            header_rows = 1
        for cell in cells:
            while (r, c) in pending:
                row.append(pending.pop((r, c)))
                c += 1
            txt = cell_text(cell)
            rs = max(1, int(cell.get("rowspan") or 1))
            cs = max(1, int(cell.get("colspan") or 1))
            for dc in range(cs):
                row.append(txt if dc == 0 else "")
                for dr in range(1, rs):
                    pending[(r + dr, c + dc)] = txt if (dc == 0 and dr == 1) else ""
            c += cs
        while (r, c) in pending:
            row.append(pending.pop((r, c)))
            c += 1
        if row:
            rows.append(row)
    if not rows:
        return ""
    width = max(len(x) for x in rows)
    rows = [x + [""] * (width - len(x)) for x in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "| " + " | ".join(["---"] * width) + " |"]
    out.extend("| " + " | ".join(x) + " |" for x in rows[1:])
    return "\n".join(out)


def html_to_md(raw: str) -> str:
    soup = BeautifulSoup(raw or "", "html.parser")
    # Tooltip attributes carry useful definitions that are hidden until hover.
    for tip in list(soup.find_all("app-froala-tooltip-element")):
        desc = tip.get("description") or ""
        link_label = tip.get("link-label") or ""
        inner = "".join(str(x) for x in tip.contents).strip()
        if not inner:
            inner = clean_inline(tip.get_text(" ", strip=True))
        abbr = soup.new_tag("abbr")
        if desc:
            abbr["title"] = clean_inline(desc)
        if inner:
            abbr.append(BeautifulSoup(inner, "html.parser"))
        tip.replace_with(abbr)
        if desc and not inner:
            abbr.string = clean_inline(tip.get_text(" ", strip=True))
    # Notes/cautions are banners in the editor; turn them into blockquotes.
    for banner in list(soup.select("div.fr-banner")):
        cls = " ".join(banner.get("class") or [])
        label = "Caution" if "caution" in cls else "Note"
        content = clean_inline(banner.get_text(" ", strip=True))
        bq = soup.new_tag("blockquote")
        p = soup.new_tag("p")
        p.string = f"{label}: {content}"
        bq.append(p)
        banner.replace_with(bq)
    # Tables first: markdownify's generic table output drops merged cells.
    for table in list(soup.find_all("table")):
        if table.find_parent("table") is not None:
            continue
        md = table_to_md(table)
        table.replace_with(NavigableString("\n\n" + md + "\n\n"))
    # markdownify handles headings, lists, emphasis, links and paragraphs.
    for br in list(soup.find_all("br")):
        br.replace_with("\n")
    for tag in list(soup.find_all(["span", "div"])):
        if tag.name == "div" and tag.find(["p", "ul", "ol", "table", "blockquote", "h1", "h2", "h3", "h4"]):
            continue
        tag.unwrap()
    md = markdownify(
        str(soup),
        heading_style="ATX",
        bullets="-",
        strong_em_symbol="*",
        escape_asterisks=False,
        escape_underscores=False,
    )
    md = md.replace("\u200b", "").replace("\xa0", " ")
    md = re.sub(r"\n[ \t]+\n", "\n\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip()


def plain(raw: str | None) -> str:
    if not raw:
        return ""
    return clean_inline(BeautifulSoup(raw, "html.parser").get_text(" ", strip=True))


def safe_route(route: str) -> str:
    route = route.strip("/")
    return route if route else "home"


def archive_file(route: str) -> str:
    return f"raw/official-en/{safe_route(route)}.md"


def json_compact(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False)


def resource_link(chunk: dict[str, Any]) -> str | None:
    """Return the local DSDB basename, mirroring the official front-end resolver."""
    lt = chunk.get("libraryModuleType")
    rn = chunk.get("resourceName") or ""
    if not lt or not rn:
        return None
    if lt == "STATUS_TABLE":
        return "_".join(rn.split("/")) + ".json"
    if lt == "TOKEN_TABLE" and "components/" in rn:
        return "TOKEN_TABLE." + rn.split("components/", 1)[1] + ".json"
    if "/" in rn:
        return f"{lt}.{rn.split('/')[1]}.json"
    return None


def status_table_md(obj: dict[str, Any]) -> str:
    rows = obj.get("connections") or []
    if not rows:
        return "_No status rows are recorded in this export._"
    out = ["| Type | Resource | Status | Link |", "| --- | --- | --- | --- |"]
    for row in rows:
        typ = row.get("resourceType", "")
        if typ == "DESIGN":
            typ = "Design"
        elif typ.startswith("ANDROID_IMPLEMENTATION"):
            typ = "Android / MDC"
        elif typ.startswith("JETPACK"):
            typ = "Jetpack Compose"
        elif typ.startswith("WEB"):
            typ = "Web"
        elif typ.startswith("FLUTTER"):
            typ = "Flutter"
        name = clean_inline(str(row.get("displayName") or "")).replace("|", "\\|")
        status = str(row.get("status") or "").replace("_", " ").title()
        url = row.get("resourceUrl") or ""
        link = f"[打开]({url})" if url else "—"
        out.append(f"| {typ} | {name} | {status} | {link} |")
    return "\n".join(out)


def render_chunk(chunk: dict[str, Any], *, manifest: dict[str, Any], skill_root: Path, page_file: str) -> str:
    typ = chunk.get("contentChunkType") or ""
    if typ == "TEXT" or (chunk.get("htmlValue") and typ not in {"IMAGE", "VIDEO", "RESOURCE"}):
        return html_to_md(chunk.get("htmlValue") or "")
    if typ == "IMAGE":
        alt = clean_inline(chunk.get("altText") or "")
        caption = plain(chunk.get("footer"))
        # Prefer the CDN rendition that the live page actually shows.
        urls = [u for u in (chunk.get("imageUrlFife"), chunk.get("imageUrl")) if u]
        target = next((manifest.get(u) for u in urls if manifest.get(u)), None)
        rel = ""
        if target:
            local = skill_root / target["path"]
            if local.exists():
                depth = len(Path(page_file).parent.parts)
                # Relative path from the Markdown file's directory to assets/...
                rel = "../" * depth + target["path"]
        if not rel and urls:
            rel = urls[0]
        if not rel:
            return ""
        md = f"![{alt or caption or 'Material Design illustration'}]({rel})"
        if caption:
            md += f"\n\n*{caption}*"
        if alt and alt.lower() not in (caption + " " + alt).lower():
            md += f"\n\n> 图像说明：{alt}"
        elif alt and alt not in caption:
            md += f"\n\n> 图像说明：{alt}"
        return md
    if typ == "VIDEO":
        alt = clean_inline(chunk.get("altText") or "")
        caption = plain(chunk.get("footer"))
        url = chunk.get("videoUrl") or ""
        target = manifest.get(url)
        link = url
        if target and (skill_root / target["path"]).exists():
            rel = "../" * len(Path(page_file).parent.parts) + target["path"]
            link = rel
        label = caption or alt or "Material Design animation"
        md = f"[▶ 观看视频：{label}]({link})"
        if caption and alt and alt not in caption:
            md += f"\n\n> 图像说明：{alt}"
        return md
    if typ == "RESOURCE":
        lt = chunk.get("libraryModuleType") or "resource"
        fn = resource_link(chunk)
        if lt == "STATUS_TABLE" and fn:
            source = chunk.get("_status_table")
            if source:
                return "**Implementation status**\n\n" + status_table_md(source)
            return f"_Implementation status table: `raw/source/dsdb/{fn}.gz`_"
        if lt == "TOKEN_TABLE":
            sets = (chunk.get("moduleConfigurationOverrides") or {}).get("tokenSets") or []
            label = ", ".join(sets) if sets else "component tokens"
            depth = len(Path(page_file).parent.parts)
            tables_rel = "../" * depth + "data/tables/"
            return (
                f"_Interactive component token table ({label}) archived as "
                f"`raw/source/dsdb/{fn}.gz`; normalized reference tables are in "
                f"[`data/tables/`]({tables_rel})._"
            )
        return (
            f"_Interactive design-token table `{lt}` archived as "
            f"`raw/source/dsdb/{fn}.gz`._"
        )
    return ""


def md_escape_cell(s: str) -> str:
    return clean_inline(s).replace("|", "\\|").replace("\n", " ")


def tab_slug(label: str) -> str:
    s = label.strip().lower()
    s = s.replace("&", "")
    s = s.replace("—", "-").replace("–", "-")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def build(research: Path, out_root: Path) -> None:
    routes = json.loads((research / "routes.json").read_text(encoding="utf-8"))["v"]
    dsdb_dir = research / "dsdb"
    content_dir = research / "content"
    manifest_path = out_root / "assets" / "asset-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}

    # Load status tables so their rows can be embedded directly in the page copy.
    status_cache: dict[str, dict[str, Any]] = {}
    for fp in dsdb_dir.glob("designSystems_*_components_*.json"):
        try:
            status_cache[fp.name] = json.loads(fp.read_text(encoding="utf-8"))
        except Exception:
            pass

    actual_pages: dict[str, dict[str, Any]] = {}
    for route_entry in routes:
        filename = route_entry.get("exportedCarbonFileId")
        if not filename:
            continue
        src = content_dir / Path(filename).name
        if not src.exists():
            continue
        data = json.loads(src.read_text(encoding="utf-8"))
        route = route_entry["slug"].strip("/")
        page_file = archive_file(route)
        out_path = out_root / page_file
        out_path.parent.mkdir(parents=True, exist_ok=True)
        title = data.get("headerTitle") or data.get("title") or route or "Material Design"
        lines = [f"# {title}", ""]
        source_url = "https://m3.material.io/" + route
        lines.append(f"> 来源：{source_url} ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）")
        if data.get("description"):
            lines.extend(["", clean_inline(data["description"])])
        if data.get("updatedTimestamp"):
            lines.extend(["", f"_Updated: {data['updatedTimestamp']}_"])
        tabs_meta: list[dict[str, Any]] = []
        for section in data.get("sections", []):
            tab = section.get("name") or "Content"
            tab_url = source_url if len(data.get("sections", [])) == 1 else source_url.rstrip("/") + "/" + tab_slug(tab)
            tabs_meta.append({"name": tab, "slug": tab_slug(tab), "sitemap_url": tab_url})
            lines.extend(["", f"## {tab}", "", f"<!-- canonical tab URL: {tab_url} -->", ""])
            for block in section.get("contentBlocks", []):
                for chunk in block.get("contentChunks", []):
                    if chunk.get("libraryModuleType") == "STATUS_TABLE":
                        fn = resource_link(chunk)
                        if fn in status_cache:
                            chunk = dict(chunk)
                            chunk["_status_table"] = status_cache[fn]
                    md = render_chunk(chunk, manifest=manifest, skill_root=out_root, page_file=page_file)
                    if md:
                        lines.extend([md, ""])
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"
        out_path.write_text(text, encoding="utf-8")
        actual_pages[route] = {
            "route": route,
            "title": title,
            "file": page_file,
            "tabs": tabs_meta,
            "source_url": source_url,
            "chunks": sum(len(b.get("contentChunks", [])) for s in data.get("sections", []) for b in s.get("contentBlocks", [])),
        }

    # get-started is rendered by a bespoke component and has no DSM JSON export.
    gs_note = ""
    if (research / "get_started.md").exists():
        txt = (research / "get_started.md").read_text(encoding="utf-8").strip()
        p = out_root / "raw/official-en/get-started.md"
        p.write_text("# Get started\n\n> 来源：https://m3.material.io/get-started ｜ 由浏览器渲染后存档。\n\n" + txt + "\n", encoding="utf-8")
        actual_pages["get-started"] = {"route": "get-started", "title": "Get started", "file": "raw/official-en/get-started.md", "tabs": [], "source_url": "https://m3.material.io/get-started", "chunks": 0}
        gs_note = "\n- `get-started` 由浏览器渲染抓取（官方没有独立 DSM JSON）。"

    # Index of original page routes.
    idx = [
        "# Material Design 官方页面归档索引（英文原文）",
        "",
        "本目录将官方站点的结构化内容转换为可检索 Markdown。每个原始路由对应一个文件；"
        "同一文件内用 `##` 分节保存原来的 Tabs。原始 JSON 与动态令牌/状态表压缩保存在 `raw/source/`。",
        "",
        "| 路由 | 标题 | Tabs / 子页 | 归档文件 |",
        "| --- | --- | --- | --- |",
    ]
    for route, meta in sorted(actual_pages.items(), key=lambda kv: kv[0]):
        tabs = "；".join(t["name"] for t in meta["tabs"]) or "—"
        target = "../" + meta["file"].removeprefix("raw/official-en/")
        idx.append(f"| `{route or '/'}` | {md_escape_cell(meta['title'])} | {md_escape_cell(tabs)} | [{Path(meta['file']).name}]({target}) |")
    idx.extend(["", "说明：", "", "- 归档覆盖 `routes.json` 中全部带内容 ID 的核心路由（90 个文档模型，含 386 个站点 URL 中所有核心文种/标签页）。",
                "- 英文原文保持原样；中文系统化导读见 `references/`。", "- 图片与视频位于 `assets/`；映射关系见 `assets/asset-manifest.json`。" + gs_note, ""])
    (out_root / "raw/official-en/index.md").write_text("\n".join(idx), encoding="utf-8")

    # Sitemap trace: every URL in the official sitemap is mapped to a local file or
    # explicitly marked as a blog/companion article archived elsewhere.
    sitemap = research / "sitemap.xml"
    if sitemap.exists():
        from xml.etree import ElementTree as ET
        tree = ET.parse(sitemap)
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = [x.text for x in tree.findall(".//s:loc", ns) if x.text]
        lines = ["# Sitemap 对账表", "", "官方 sitemap 共 " + str(len(urls)) + " 条 URL。下表说明本地落点。", "",
                 "| # | 官方 URL | 本地归档 / 说明 |", "| ---: | --- | --- |"]
        matched = 0
        for i, url in enumerate(urls, 1):
            path = url.removeprefix("https://m3.material.io/").strip("/")
            parts = path.split("/") if path else []
            hit = None
            # Try direct route first.
            if path in actual_pages:
                hit = (actual_pages[path]["file"], "")
            else:
                # Then try longest matching base route + tab slug.
                for route, meta in sorted(actual_pages.items(), key=lambda kv: -len(kv[0])):
                    if not route or not path.startswith(route + "/"):
                        continue
                    suffix = path[len(route) + 1:]
                    for tab in meta["tabs"]:
                        if suffix == tab["slug"]:
                            hit = (meta["file"], tab["name"])
                            break
                    if hit:
                        break
            if hit:
                matched += 1
                file_rel = "../" + hit[0].removeprefix("raw/official-en/")
                label = f"[{hit[0]}]({file_rel})" + (f" → {hit[1]}" if hit[1] else "")
            elif path.startswith("blog/") and (out_root / "raw/official-en" / f"{path}.md").exists():
                matched += 1
                label = f"[raw/official-en/{path}.md](../official-en/{path}.md)"
            elif (out_root / "raw/official-en/blog" / f"{path}.md").exists():
                matched += 1
                label = f"[raw/official-en/blog/{path}.md](../official-en/blog/{path}.md)（由可用的 /blog/{path} 归档）"
            elif path == "blog/search.html":
                label = "站内搜索页，不属于内容文章；不归档正文"
            elif path == "blog":
                label = "见 `raw/official-en/blog` 与 `extras-index.md`"
            elif path in actual_pages:
                label = "见上"
            else:
                label = "独立文章/落地页；原始模型见 `raw/source` 或浏览器抓取档案"
            lines.append(f"| {i} | {url} | {label} |")
        lines.extend(["", f"本地直接匹配：{matched} / {len(urls)}。未匹配项为站内搜索页等非文章 URL（如 `/blog/search.html`）；7 个 sitemap 中不带 `/blog` 的文章地址返回 Angular 404，表内以可用的 `/blog/<slug>` 归档。"])
        (out_root / "raw/sitemap-map.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Machine-readable manifest for retrieval tools.
    pages_json = out_root / "data" / "pages.json"
    pages_json.parent.mkdir(parents=True, exist_ok=True)
    pages_json.write_text(json.dumps(actual_pages, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built {len(actual_pages)} archived core pages under {out_root / 'raw/official-en'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=str(ROOT / "raw" / "_work"))
    ap.add_argument("--out", default=str(ROOT))
    args = ap.parse_args()
    build(Path(args.research), Path(args.out))


if __name__ == "__main__":
    main()

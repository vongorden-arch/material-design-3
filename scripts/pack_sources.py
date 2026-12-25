#!/usr/bin/env python3
"""Compress official source models into raw/source for self-contained redistribution."""
from __future__ import annotations

import argparse
import gzip
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def gz_file(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    with open(src, "rb") as fi, gzip.open(tmp, "wb", compresslevel=9) as fo:
        shutil.copyfileobj(fi, fo, length=1024 * 1024)
    os.replace(tmp, dest)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=str(ROOT / "raw" / "_work"))
    ap.add_argument("--out", default=str(ROOT))
    args = ap.parse_args()
    research, out = Path(args.research), Path(args.out)
    dest_root = out / "raw" / "source"
    count = 0
    bytes_in = bytes_out = 0
    for sub in ("content", "dsdb", "extra_content"):
        for src in sorted((research / sub).glob("*.json")):
            dest = dest_root / sub / (src.name + ".gz")
            if dest.exists() and dest.stat().st_size > 20:
                bytes_in += src.stat().st_size
                bytes_out += dest.stat().st_size
                continue
            gz_file(src, dest)
            count += 1
            bytes_in += src.stat().st_size
            bytes_out += dest.stat().st_size
    for name in ("routes.json", "sitemap.xml", "extra_manifest.json"):
        src = research / name
        if src.exists():
            dest = dest_root / (name + ".gz")
            gz_file(src, dest)
            count += 1
            bytes_in += src.stat().st_size
            bytes_out += dest.stat().st_size
    gs = research / "get_started.md"
    if gs.exists():
        shutil.copy2(gs, dest_root / "get_started.md")
    (dest_root / "README.md").write_text(
        "# 原始来源模型\n\n"
        "- `routes.json.gz`: Angular 应用的官方路由清单（slug → exportedCarbonFileId）。\n"
        "- `content/*.json.gz`: 90 个核心页面的 DSM 内容模型，含全部 Tabs 的原始 HTML、图片、视频、资源引用。\n"
        "- `dsdb/*.json.gz`: 79 个动态表（COLOR/TYPOGRAPHY/MEASUREMENT/ELEVATION/STATE/SHAPE/MOTION、组件 token/status 表）。\n"
        "- `extra_content/*.json.gz`: 有 DSM 模型的博客/专题文章原文。\n"
        "- `extra_manifest.json.gz`: 额外页面的 URL、标题、抓取方式与本地归档路径。\n"
        "- `sitemap.xml.gz`: 抓取时的官方 sitemap（386 条 URL）。\n"
        "- `get_started.md`: get-started 独家页面的浏览器渲染文本。\n\n"
        "这些是官方网页公开提供的数据模型，用于离线可追溯；不包含 Google 的商业机密或后台源码。\n",
        encoding="utf-8",
    )
    print(f"packed: new={count}, files={sum(1 for _ in dest_root.rglob('*.gz'))}, raw={bytes_in/1024/1024:.1f} MB -> gz={bytes_out/1024/1024:.1f} MB")


if __name__ == "__main__":
    main()

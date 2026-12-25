#!/usr/bin/env python3
"""Summarize archived DSM dynamic tables into machine-readable indexes."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from build_archive import resource_link

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=str(ROOT / "raw" / "_work"))
    ap.add_argument("--out", default=str(ROOT))
    args = ap.parse_args()
    research, out = Path(args.research), Path(args.out)
    dsdb = research / "dsdb"
    out_dir = out / "data" / "tables"
    out_dir.mkdir(parents=True, exist_ok=True)
    routes = json.loads((research / "routes.json").read_text(encoding="utf-8"))["v"]
    refs: dict[str, list[dict]] = {}
    for entry in routes:
        filename = entry.get("exportedCarbonFileId")
        if not filename:
            continue
        src = research / "content" / Path(filename).name
        if not src.exists():
            continue
        page = json.loads(src.read_text(encoding="utf-8"))
        for section in page.get("sections", []):
            for block in section.get("contentBlocks", []):
                for chunk in block.get("contentChunks", []):
                    if chunk.get("libraryModuleType"):
                        fn = resource_link(chunk)
                        if fn:
                            refs.setdefault(fn, []).append({
                                "route": entry["slug"] or "home",
                                "tab": section.get("name"),
                                "type": chunk["libraryModuleType"],
                                "tokenSets": (chunk.get("moduleConfigurationOverrides") or {}).get("tokenSets", []),
                            })
    status_index: dict[str, dict] = {}
    token_index: dict[str, list[dict]] = {}
    for fn, usages in sorted(refs.items()):
        fp = dsdb / fn
        if not fp.exists():
            continue
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except Exception:
            continue
        if fn.startswith("designSystems_") and "components_" in fn:
            system = data
            for usage in usages:
                route = usage["route"]
                status_index[route] = {
                    "displayName": system.get("displayName"),
                    "definition": system.get("definition"),
                    "connections": [
                        {
                            "displayName": (x.get("displayName") or "").strip(),
                            "resourceType": x.get("resourceType"),
                            "status": x.get("status"),
                            "resourceUrl": x.get("resourceUrl"),
                        }
                        for x in system.get("connections", [])
                    ],
                }
        else:
            system = data.get("system", {})
            tokens = system.get("tokens", [])
            for usage in usages:
                token_index.setdefault(usage["route"], []).append({
                    "file": fn,
                    "type": usage["type"],
                    "tab": usage["tab"],
                    "tokenCount": len(tokens),
                    "tokenSetCount": len(system.get("tokenSets", [])),
                    "requestedTokenSets": usage.get("tokenSets", []),
                })
    (out_dir / "component-status.json").write_text(json.dumps(status_index, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "token-index.json").write_text(json.dumps(token_index, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# 动态表索引（DSM dsdb）",
        "",
        "这些表在原网站是交互模块。完整原始表（含上下文/平台/对比度等变体）压缩保存在 `raw/source/dsdb/`；下面是用途与来源索引。",
        "",
        "| 文件（点击查看 gz 原文） | 类型 | 来源路由 / Tab | 规模 |",
        "| --- | --- | --- | --- |",
    ]
    for fn, usages in sorted(refs.items()):
        fp = dsdb / fn
        if not fp.exists():
            continue
        kind = usages[0]["type"]
        route_labels = "；".join(f"`{u['route']}` / {u['tab']}" for u in usages[:3])
        if len(usages) > 3:
            route_labels += f" 等 {len(usages)} 处"
        size = "状态表" if kind == "STATUS_TABLE" else f"{kind}，{(fp.stat().st_size / 1024):.0f} KB"
        link = f"../../raw/source/dsdb/{fn}.gz"
        lines.append(f"| [{fn}]({link}) | {kind} | {route_labels} | {size} |")
    lines += ["", "另：`component-status.json` 是从状态表提取的组件实现状态；`token-index.json` 列出每个路由关联的令牌表与 token 数。", ""]
    (out_dir / "index.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"tables indexed: status routes={len(status_index)}, token routes={len(token_index)}, refs={len(refs)}")


if __name__ == "__main__":
    main()

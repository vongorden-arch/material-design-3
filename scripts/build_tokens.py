#!/usr/bin/env python3
"""Normalize selected official DSM token tables into JSON and starter CSS.

Only values that can be selected as the third-party (3P) baseline light/dark
theme are resolved into CSS.  The complete, contextual tables stay archived.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STYLES = [
    "display-large", "display-medium", "display-small",
    "headline-large", "headline-medium", "headline-small",
    "title-large", "title-medium", "title-small",
    "body-large", "body-medium", "body-small",
    "label-large", "label-medium", "label-small",
]


def load_system(dsdb: Path, name: str) -> dict:
    return json.loads((dsdb / name).read_text(encoding="utf-8"))["system"]


def resolve_colors(system: dict) -> dict:
    tag_meta: dict[str, tuple[str | None, str]] = {}
    for group in system.get("contextTagGroups", []):
        for tag in group.get("tags", []):
            tid = tag["name"].split("/")[-1]
            tag_meta[tid] = (group.get("displayName"), tag.get("displayName") or tag.get("tagName") or tid)
    for tag in system.get("tags", []):
        tid = tag["name"].split("/")[-1]
        tag_meta.setdefault(tid, (None, tag.get("displayName") or tag.get("tagName") or tid))
    vals: dict[str, list[dict]] = defaultdict(list)
    for value in system["values"]:
        vals[value["name"].rsplit("/values/", 1)[0]].append(value)
    tokmap = {t["tokenName"]: t for t in system["tokens"]}

    def pick(token: dict, theme: str):
        allowed = {"3P", "Light" if theme == "light" else "Dark", "Default", "Web", "Auto", "None"}
        candidates = []
        for value in vals.get(token["name"], []):
            if value.get("undefined"):
                continue
            data = {k: value[k] for k in value if k not in {
                "name", "revisionId", "revisionCreateTime", "state", "createTime",
                "contextTags", "specificityScore",
            }}
            if not data:
                continue
            names = [tag_meta.get(x.split("/")[-1], (None, ""))[1] for x in value.get("contextTags", [])]
            if any(name not in allowed for name in names):
                continue
            candidates.append((int(value.get("specificityScore") or 0), value))
        candidates.sort(key=lambda pair: pair[0], reverse=True)
        return candidates[0][1] if candidates else None

    def resolve(name: str, theme: str, seen: set[str] | None = None) -> str | None:
        seen = seen or set()
        if name in seen:
            return None
        seen.add(name)
        token = tokmap.get(name)
        if not token:
            return None
        value = pick(token, theme)
        if not value:
            return None
        if "tokenName" in value:
            return resolve(value["tokenName"], theme, seen)
        if "color" in value:
            c = value["color"]
            return "#" + "".join(f"{round(c.get(k, 0) * 255):02X}" for k in ("red", "green", "blue"))
        return None

    result: dict[str, dict[str, str]] = {"light": {}, "dark": {}}
    for theme in ("light", "dark"):
        for token in system["tokens"]:
            name = token["tokenName"]
            if name.startswith("md.sys.color."):
                hexv = resolve(name, theme)
                if hexv:
                    result[theme][name.removeprefix("md.sys.color.")] = hexv
    return result


def resolve_typography(system: dict) -> dict:
    tag_meta: dict[str, tuple[str | None, str]] = {}
    for group in system.get("contextTagGroups", []):
        for tag in group.get("tags", []):
            tid = tag["name"].split("/")[-1]
            tag_meta[tid] = (group.get("displayName"), tag.get("displayName") or tag.get("tagName") or tid)
    for tag in system.get("tags", []):
        tid = tag["name"].split("/")[-1]
        tag_meta.setdefault(tid, (None, tag.get("displayName") or tag.get("tagName") or tid))
    vals: dict[str, list[dict]] = defaultdict(list)
    for value in system["values"]:
        vals[value["name"].rsplit("/values/", 1)[0]].append(value)
    tokmap = {t["tokenName"]: t for t in system["tokens"]}
    allowed = {"3P", "Static", "Default", "Web", "Auto", "None", "Mobile", "Desktop", "Light", "Dark"}

    def base(name: str, depth: int = 0):
        if depth > 6:
            return None
        token = tokmap.get(name)
        if not token:
            return None
        values = vals.get(token["name"], [])
        clean = {"name", "revisionId", "revisionCreateTime", "state", "createTime",
                 "contextTags", "specificityScore"}
        candidates = []
        for value in values:
            if value.get("undefined"):
                continue
            data = {k: value[k] for k in value if k not in clean}
            if not data:
                continue
            names = [tag_meta.get(x.split("/")[-1], (None, ""))[1] for x in value.get("contextTags", [])]
            if any(n not in allowed for n in names):
                continue
            candidates.append((int(value.get("specificityScore") or 0), value))
        if not candidates:
            return None
        candidates.sort(key=lambda pair: pair[0], reverse=True)
        value = candidates[0][1]
        if "tokenName" in value:
            return base(value["tokenName"], depth + 1)
        return value

    out: dict[str, dict[str, dict]] = {}
    for prefix, label in (("md.sys.typescale.", "baseline"), ("md.sys.typescale.emphasized.", "emphasized")):
        group = {}
        for style in STYLES:
            def number(prop: str, shape: str):
                v = base(prefix + style + "." + prop)
                return v.get(shape, {}).get("value", 0) if v else 0
            weight_v = base(prefix + style + ".weight")
            font_v = base(prefix + style + ".font")
            fonts = font_v.get("fontNames", {}).get("values", []) if font_v else []
            group[style] = {
                "size": number("size", "fontSize"),
                "lineHeight": number("line-height", "lineHeight"),
                "tracking": number("tracking", "fontTracking"),
                "weight": weight_v.get("fontWeight", 400) if weight_v else 400,
                "font": fonts[0] if fonts else "Roboto",
            }
        out[label] = group
    return out


def extract_simple(system: dict) -> dict:
    vals: dict[str, list[dict]] = defaultdict(list)
    for v in system["values"]:
        vals[v["name"].rsplit("/values/", 1)[0]].append(v)
    out = {}
    for t in system["tokens"]:
        values = vals.get(t["name"], [])
        clean = {"name", "revisionId", "revisionCreateTime", "state", "createTime", "contextTags", "specificityScore", "tokenName"}
        chosen = next((v for v in values if not v.get("contextTags") and any(k not in clean for k in v)), None)
        if chosen is None:
            chosen = next((v for v in values if not v.get("undefined") and any(k not in clean for k in v)), None)
        if chosen:
            out[t["tokenName"]] = {k: v for k, v in chosen.items() if k not in clean}
    return out


def px_rem(value: float) -> str:
    value = round(float(value), 4)
    if value == 0:
        return "0rem"
    return f"{value / 16:.5f}".rstrip("0").rstrip(".") + "rem"


def build_css(colors: dict, typo: dict, shape: list[tuple[str, str]], spacing: list[tuple[str, int]],
              elevation: list[tuple[int, int]], state: dict, out_css: Path) -> None:
    lines = [
        "/* Material Design 3 baseline starter tokens.",
        " * Source: official DSM snapshot 2026-12-17_12-20-16, third-party (3P) baseline context.",
        " * Full contextual tables: raw/source/dsdb/ ; normalized data: data/tokens/.",
        " * Shadows and font stacks are practical web defaults, not platform-mandated values.",
        " */",
        ":root {",
        "  color-scheme: light;",
        "  --md-ref-typeface-brand: 'Google Sans Flex', 'Google Sans', 'Roboto', 'Noto Sans SC', system-ui, sans-serif;",
        "  --md-ref-typeface-plain: 'Roboto Flex', 'Roboto', 'Noto Sans SC', system-ui, sans-serif;",
    ]

    def emit_colors(theme: str):
        for role, val in colors[theme].items():
            lines.append(f"  --md-sys-color-{role}: {val};")

    emit_colors("light")
    lines.append("}")
    lines.append('[data-theme="dark"] {')
    lines.append("  color-scheme: dark;")
    emit_colors("dark")
    lines.append("}")
    lines.append("@media (prefers-color-scheme: dark) {")
    lines.append('  :root:not([data-theme="light"]) {')
    lines.append("    color-scheme: dark;")
    for role, val in colors["dark"].items():
        lines.append(f"    --md-sys-color-{role}: {val};")
    lines.append("  }")
    lines.append("}")
    lines.append(":root {")
    for family, group in typo.items():
        for style, spec in group.items():
            prefix = f"--md-sys-typescale-{family}-{style}"
            lines += [
                f"  {prefix}-size: {px_rem(spec['size'])};",
                f"  {prefix}-line-height: {px_rem(spec['lineHeight'])};",
                f"  {prefix}-weight: {spec['weight']};",
                f"  {prefix}-tracking: {px_rem(spec['tracking'])};",
            ]
    for name, size in shape:
        lines.append(f"  --md-sys-shape-corner-{name}: {size};")
    for name, value in spacing:
        lines.append(f"  --md-sys-measurement-{name}: {px_rem(value)};")
    for name, op in state.items():
        lines.append(f"  --md-sys-state-{name}: {op};")
    lines += [
        "  --md-sys-state-focus-indicator-thickness: 3px;",
        "  --md-sys-state-focus-indicator-outer-offset: 2px;",
        "  --md-sys-state-focus-indicator-inner-offset: -3px;",
    ]
    for level, dp in elevation:
        lines.append(f"  --md-sys-elevation-level{level}: {px_rem(dp)};")
    # Conversion values transcribed from the official Motion > Specs table.
    motion = {
        "expressive-fast-spatial": "350ms cubic-bezier(0.42, 1.67, 0.21, 0.90)",
        "expressive-default-spatial": "500ms cubic-bezier(0.38, 1.21, 0.22, 1.00)",
        "expressive-slow-spatial": "650ms cubic-bezier(0.39, 1.29, 0.35, 0.98)",
        "expressive-fast-effects": "150ms cubic-bezier(0.31, 0.94, 0.34, 1.00)",
        "expressive-default-effects": "200ms cubic-bezier(0.34, 0.80, 0.34, 1.00)",
        "expressive-slow-effects": "300ms cubic-bezier(0.34, 0.88, 0.34, 1.00)",
        "standard-fast-spatial": "350ms cubic-bezier(0.27, 1.06, 0.18, 1.00)",
        "standard-default-spatial": "500ms cubic-bezier(0.27, 1.06, 0.18, 1.00)",
        "standard-slow-spatial": "750ms cubic-bezier(0.27, 1.06, 0.18, 1.00)",
        "standard-fast-effects": "150ms cubic-bezier(0.31, 0.94, 0.34, 1.00)",
        "standard-default-effects": "200ms cubic-bezier(0.34, 0.80, 0.34, 1.00)",
        "standard-slow-effects": "300ms cubic-bezier(0.34, 0.88, 0.34, 1.00)",
    }
    for name, val in motion.items():
        lines.append(f"  --md-sys-motion-{name}: {val};")
    lines += [
        "  --md-sys-motion-easing-standard: cubic-bezier(0.2, 0, 0, 1);",
        "  --md-sys-motion-easing-standard-decelerate: cubic-bezier(0, 0, 0, 1);",
        "  --md-sys-motion-easing-standard-accelerate: cubic-bezier(0.3, 0, 1, 1);",
        "  --md-sys-motion-easing-emphasized-decelerate: cubic-bezier(0.05, 0.7, 0.1, 1);",
        "  --md-sys-motion-easing-emphasized-accelerate: cubic-bezier(0.3, 0, 0.8, 0.15);",
    ]
    for name, ms in {
        "short1": 50, "short2": 100, "short3": 150, "short4": 200,
        "medium1": 250, "medium2": 300, "medium3": 350, "medium4": 400,
        "long1": 450, "long2": 500, "long3": 550, "long4": 600,
        "extra-long1": 700, "extra-long2": 800, "extra-long3": 900, "extra-long4": 1000,
    }.items():
        lines.append(f"  --md-sys-motion-duration-{name}: {ms}ms;")
    # Subtle web shadows. Elevation docs say shadows are optional and platform-defined.
    shadows = {
        0: "none",
        1: "0 1px 2px rgba(0,0,0,.30), 0 1px 3px 1px rgba(0,0,0,.15)",
        2: "0 1px 2px rgba(0,0,0,.30), 0 2px 6px 2px rgba(0,0,0,.15)",
        3: "0 1px 3px rgba(0,0,0,.30), 0 4px 8px 3px rgba(0,0,0,.15)",
        4: "0 2px 3px rgba(0,0,0,.30), 0 4px 10px 3px rgba(0,0,0,.15)",
        5: "0 4px 4px rgba(0,0,0,.30), 0 6px 12px 4px rgba(0,0,0,.15)",
    }
    for level, val in shadows.items():
        lines.append(f"  --md-sys-elevation-shadow-{level}: {val};")
    lines.append("  --md-sys-breakpoint-compact: 0;")
    lines.append("  --md-sys-breakpoint-medium: 600px;")
    lines.append("  --md-sys-breakpoint-expanded: 840px;")
    lines.append("  --md-sys-breakpoint-large: 1200px;")
    lines.append("  --md-sys-breakpoint-extra-large: 1600px;")
    lines += ["}", "", "/* Utility typography classes: baseline and emphasized. */"]
    for family, group in typo.items():
        for style, spec in group.items():
            prefix = f"--md-sys-typescale-{family}-{style}"
            face = "var(--md-ref-typeface-brand)" if style.startswith(("display", "headline", "title-large")) else "var(--md-ref-typeface-plain)"
            lines += [
                f".md-{family}-{style} {{",
                f"  font-family: {face};",
                f"  font-size: var({prefix}-size);",
                f"  line-height: var({prefix}-line-height);",
                f"  font-weight: var({prefix}-weight);",
                f"  letter-spacing: var({prefix}-tracking);",
                "  font-style: normal;",
                "}",
            ]
    lines += ["", "@media (prefers-reduced-motion: reduce) {",
              "  *, *::before, *::after { animation-duration: 1ms !important; animation-iteration-count: 1 !important; transition-duration: 1ms !important; scroll-behavior: auto !important; }",
              "}", ""]
    out_css.parent.mkdir(parents=True, exist_ok=True)
    out_css.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=str(ROOT / "raw" / "_work"))
    ap.add_argument("--out", default=str(ROOT))
    args = ap.parse_args()
    out = Path(args.out)
    dsdb = Path(args.research) / "dsdb"
    out_tokens = out / "data" / "tokens"
    out_tokens.mkdir(parents=True, exist_ok=True)
    color_sys = load_system(dsdb, "COLOR.20543ce18892f7d9.json")
    colors = resolve_colors(color_sys)
    (out_tokens / "color-baseline.json").write_text(json.dumps(colors, ensure_ascii=False, indent=2), encoding="utf-8")
    typo = resolve_typography(load_system(dsdb, "TYPOGRAPHY.20543ce18892f7d9.json"))
    (out_tokens / "typography.json").write_text(json.dumps(typo, ensure_ascii=False, indent=2), encoding="utf-8")
    elevation_simple = extract_simple(load_system(dsdb, "ELEVATION.20543ce18892f7d9.json"))
    elevation = []
    for k, v in elevation_simple.items():
        m = re.fullmatch(r"md\.sys\.elevation\.level(\d)", k)
        if m and "elevation" in v:
            elevation.append((int(m.group(1)), v["elevation"].get("value", 0)))
    elevation.sort()
    (out_tokens / "elevation.json").write_text(json.dumps({f"level{n}": {"dp": d} for n, d in elevation}, ensure_ascii=False, indent=2), encoding="utf-8")
    spacing_simple = extract_simple(load_system(dsdb, "MEASUREMENT.20543ce18892f7d9.json"))
    spacing = []
    for k, v in spacing_simple.items():
        m = re.fullmatch(r"md\.sys\.measurement\.(space\d+)", k)
        if m and "length" in v:
            spacing.append((m.group(1), v["length"].get("value", 0)))
    spacing.sort(key=lambda x: int(x[0].removeprefix("space")))
    (out_tokens / "spacing.json").write_text(json.dumps({k: {"dp": v} for k, v in spacing}, ensure_ascii=False, indent=2), encoding="utf-8")
    shape = [("none", "0rem"), ("extra-small", "0.25rem"), ("small", "0.5rem"), ("medium", "0.75rem"),
             ("large", "1rem"), ("large-increased", "1.25rem"), ("extra-large", "1.75rem"),
             ("extra-large-increased", "2rem"), ("extra-extra-large", "3rem"), ("full", "9999px")]
    (out_tokens / "shape.json").write_text(json.dumps({k: {"css": v, "dp": None if k == "full" else float(v.removesuffix("rem")) * 16} for k, v in shape}, ensure_ascii=False, indent=2), encoding="utf-8")
    state = {"hover-opacity": 0.08, "focus-opacity": 0.10, "pressed-opacity": 0.10, "dragged-opacity": 0.16, "disabled-opacity": 0.38}
    (out_tokens / "state.json").write_text(json.dumps(state, indent=2), encoding="utf-8")
    (out_tokens / "breakpoints.json").write_text(json.dumps({
        "compact": {"min": 0, "max": 599}, "medium": {"min": 600, "max": 839},
        "expanded": {"min": 840, "max": 1199}, "large": {"min": 1200, "max": 1599},
        "extra-large": {"min": 1600, "max": None},
    }, indent=2), encoding="utf-8")
    build_css(colors, typo, shape, spacing, elevation, state, out / "starter" / "css" / "tokens.css")
    print("tokens written to", out_tokens)


if __name__ == "__main__":
    main()

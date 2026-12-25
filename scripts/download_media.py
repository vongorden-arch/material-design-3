#!/usr/bin/env python3
"""Download archived illustrations/animations and build assets/asset-manifest.json.

The download list is derived from the official content models only.  No scraping
of third-party pages is involved.  Existing files are kept, so the command can
be interrupted and re-run safely.

Example:
    python scripts/download_media.py --research C:\\path\\to\\research \\
        --kinds images,videos --proxy http://127.0.0.1:7890
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse

import requests


ROOT = Path(__file__).resolve().parents[1]
PRINT_LOCK = threading.Lock()


def log(*args):
    with PRINT_LOCK:
        print(*args, flush=True)


def collect_tasks(content_dir: Path) -> tuple[list[dict], list[dict]]:
    images: dict[str, dict] = {}
    videos: dict[str, dict] = {}
    for fp in sorted(content_dir.glob("*.json")):
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except Exception:
            continue
        for section in data.get("sections", []):
            for block in section.get("contentBlocks", []):
                for chunk in block.get("contentChunks", []):
                    if chunk.get("contentChunkType") == "IMAGE":
                        urls = [u for u in (chunk.get("imageUrlFife"), chunk.get("imageUrl")) if u]
                        if not urls:
                            continue
                        primary = urls[0]
                        if primary in images:
                            continue
                        original = chunk.get("imageUrl") or primary
                        ext = Path(urlparse(original).path).suffix.lower()
                        if ext not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}:
                            ext = ".png"
                        name = hashlib.sha1(primary.encode()).hexdigest()[:16] + ext
                        images[primary] = {
                            "url": primary,
                            "fallbacks": [u for u in urls if u != primary],
                            "path": f"assets/images/{name}",
                            "alt": (chunk.get("altText") or "")[:180],
                        }
                    elif chunk.get("contentChunkType") == "VIDEO":
                        url = chunk.get("videoUrl")
                        if not url or url in videos:
                            continue
                        ext = Path(urlparse(url).path).suffix.lower()
                        if ext not in {".mp4", ".webm", ".mov"}:
                            ext = ".mp4"
                        name = hashlib.sha1(url.encode()).hexdigest()[:16] + ext
                        videos[url] = {
                            "url": url,
                            "fallbacks": [],
                            "path": f"assets/videos/{name}",
                            "alt": (chunk.get("altText") or "")[:180],
                        }
    return list(images.values()), list(videos.values())


def download_one(task: dict, root: Path, proxy: str | None, timeout: float) -> tuple[bool, dict, str]:
    dest = root / task["path"]
    if dest.exists() and dest.stat().st_size > 100:
        return True, task, "exists"
    dest.parent.mkdir(parents=True, exist_ok=True)
    proxies = {"http": proxy, "https": proxy} if proxy else None
    headers = {"User-Agent": "Mozilla/5.0 (compatible; MaterialDesignArchive/1.0)"}
    last_err = ""
    for url in [task["url"]] + task.get("fallbacks", []):
        for attempt in range(3):
            tmp = dest.with_suffix(dest.suffix + ".part")
            try:
                with requests.get(url, headers=headers, proxies=proxies, stream=True, timeout=(15, timeout)) as resp:
                    resp.raise_for_status()
                    with open(tmp, "wb") as fh:
                        for block in resp.iter_content(1024 * 128):
                            if block:
                                fh.write(block)
                size = tmp.stat().st_size
                if size < 100:
                    raise RuntimeError(f"response too small ({size} bytes)")
                os.replace(tmp, dest)
                return True, task, f"{size} bytes"
            except Exception as exc:
                last_err = f"{type(exc).__name__}: {str(exc)[:160]}"
                try:
                    tmp.unlink(missing_ok=True)
                except Exception:
                    pass
                time.sleep(0.8 * (attempt + 1))
    return False, task, last_err


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=str(ROOT / "raw" / "_work"))
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--kinds", default="images,videos")
    ap.add_argument("--proxy", default=None)
    ap.add_argument("--workers-images", type=int, default=12)
    ap.add_argument("--workers-videos", type=int, default=4)
    ap.add_argument("--timeout", type=float, default=90)
    ap.add_argument("--limit-images", type=int, default=0)
    ap.add_argument("--limit-videos", type=int, default=0)
    args = ap.parse_args()
    research, out = Path(args.research), Path(args.out)
    kinds = {x.strip() for x in args.kinds.split(",") if x.strip()}
    image_tasks, video_tasks = collect_tasks(research / "content")
    if "images" in kinds and args.limit_images:
        image_tasks = image_tasks[: args.limit_images]
    if "videos" in kinds and args.limit_videos:
        video_tasks = video_tasks[: args.limit_videos]
    if "images" not in kinds:
        image_tasks = []
    if "videos" not in kinds:
        video_tasks = []
    log(f"media tasks: {len(image_tasks)} images, {len(video_tasks)} videos")
    manifest_path = out / "assets" / "asset-manifest.json"
    manifest: dict[str, dict] = {}
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            manifest = {}
    failures: list[dict] = []

    def save_manifest():
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = manifest_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, manifest_path)

    def run_group(tasks: list[dict], workers: int, label: str):
        done = 0
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(download_one, t, out, args.proxy, args.timeout): t for t in tasks}
            for fut in as_completed(futs):
                ok, task, detail = fut.result()
                done += 1
                if ok:
                    entry = {"path": task["path"], "bytes": (out / task["path"]).stat().st_size, "alt": task.get("alt", "")}
                    manifest[task["url"]] = entry
                    for fb in task.get("fallbacks", []):
                        manifest[fb] = dict(entry, original=fb)
                else:
                    failures.append({"kind": label, "url": task["url"], "alt": task.get("alt", ""), "error": detail})
                if done % 25 == 0 or done == len(tasks):
                    save_manifest()
                    log(f"{label}: {done}/{len(tasks)} (ok={done - len([f for f in failures if f['kind'] == label])}, fail={len([f for f in failures if f['kind'] == label])})")
        save_manifest()

    if image_tasks:
        run_group(image_tasks, args.workers_images, "images")
        try:
            from PIL import Image
            bad = []
            for t in image_tasks:
                p = out / t["path"]
                if p.exists():
                    try:
                        with Image.open(p) as im:
                            im.verify()
                    except Exception as exc:
                        bad.append({"url": t["url"], "error": str(exc)[:120]})
                        manifest.pop(t["url"], None)
            if bad:
                log(f"images failing integrity check: {len(bad)}")
                failures.extend({"kind": "images-invalid", **b} for b in bad)
                save_manifest()
        except ImportError:
            log("Pillow not installed; skipped image integrity verification")
    if video_tasks:
        run_group(video_tasks, args.workers_videos, "videos")
        # A few storage/CDN failures can return an HTML/XML body with a 200-like
        # transport result; reject files that are not recognizable MP4/WebM
        # containers so the Markdown rebuild keeps the original remote URL.
        bad_videos = []
        for t in video_tasks:
            p = out / t["path"]
            if not p.exists():
                continue
            head = p.open("rb").read(16)
            ext = p.suffix.lower()
            valid = (ext == ".mp4" and b"ftyp" in head[:12]) or (ext == ".webm" and head.startswith(b"\x1a\x45\xdf\xa3")) or ext == ".mov"
            if not valid:
                bad_videos.append({"kind": "videos-invalid", "url": t["url"], "error": "unrecognized video container"})
                manifest.pop(t["url"], None)
                try:
                    p.unlink()
                except Exception:
                    pass
        if bad_videos:
            log(f"videos failing container check: {len(bad_videos)}")
            failures.extend(bad_videos)
            save_manifest()
    (out / "assets" / "download-report.json").write_text(
        json.dumps({"failures": failures, "manifest_entries": len(manifest)}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    log(f"done: manifest entries={len(manifest)}, failures={len(failures)}")
    if failures:
        log("first failures:", json.dumps(failures[:5], ensure_ascii=False))


if __name__ == "__main__":
    main()

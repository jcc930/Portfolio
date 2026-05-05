# -*- coding: utf-8 -*-
"""
Jitter 等导出 Lottie 常见角标：按预合成尺寸隐藏图层，并去掉 meta.g 来源字段。
仅处理 assets 下指定 JSON（不处理 overview.json 等第三方文件）。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# 根合成里常见 Jitter 角标预合成尺寸 (w, h)
WATERMARK_PRECOMP_WH = {
    (86, 24),
    (195, 54),
    (92, 22),
}


def strip_meta(d: dict) -> bool:
    changed = False
    meta = d.get("meta")
    if not isinstance(meta, dict):
        return False
    if "g" in meta:
        del meta["g"]
        changed = True
    if not meta:
        del d["meta"]
        changed = True
    return changed


def hide_root_watermark_precomps(layers: list) -> int:
    n = 0
    for ly in layers:
        if not isinstance(ly, dict) or ly.get("ty") != 0:
            continue
        w, h = ly.get("w"), ly.get("h")
        if w is None or h is None:
            continue
        try:
            key = (int(float(w)), int(float(h)))
        except (TypeError, ValueError):
            continue
        if key in WATERMARK_PRECOMP_WH:
            ly["hd"] = True
            n += 1
    return n


def hide_scene_corner_image(layers: list) -> int:
    """Scene.json 根层常见 33x31 小图角标 (ty=2, refId 对应 asset)。"""
    n = 0
    for ly in layers:
        if not isinstance(ly, dict):
            continue
        if ly.get("ty") != 2:
            continue
        rid = ly.get("refId")
        if rid is None:
            continue
        ly["hd"] = True
        n += 1
    return n


def process_file(path: Path) -> tuple[bool, str]:
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)
    if not isinstance(data, dict):
        return False, "skip: not object"

    parts: list[str] = []
    if strip_meta(data):
        parts.append("meta")

    layers = data.get("layers")
    if not isinstance(layers, list):
        return bool(parts), ",".join(parts) or "no root layers"

    n_pre = hide_root_watermark_precomps(layers)
    if n_pre:
        parts.append(f"hide_precomp x{n_pre}")

    name = path.name
    if name == "Scene.json":
        n_img = hide_scene_corner_image(
            [ly for ly in layers if isinstance(ly, dict) and ly.get("ty") == 2]
        )
        if n_img:
            parts.append(f"hide_image x{n_img}")

    if not parts:
        return False, "unchanged"

    out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    path.write_text(out, encoding="utf-8", newline="\n")
    return True, ",".join(parts)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    assets = root / "assets"
    targets = [
        "4-5.json",
        "6-Promo-16-9-Lowercase.json",
        "Button.json",
        "ORBIT-5-01-LITE.json",
        "Scene-5.json",
        "Scene.json",
        "motion-hero-lottie.json",
    ]
    any_changed = False
    for name in targets:
        p = assets / name
        if not p.is_file():
            print(f"[skip] missing {p}")
            continue
        changed, msg = process_file(p)
        print(f"{'[ok]' if changed else '[--]'} {name}: {msg}")
        any_changed = any_changed or changed
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    sx, sy = img_w / 1000.0, img_h / 1000.0
    px = [x1 * sx, y1 * sy, x2 * sx, y2 * sy]
    limits = [img_w, img_h, img_w, img_h]
    return [int(round(min(max(v, 0.0), lim))) for v, lim in zip(px, limits)]


def _font(size: int):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow cũ không nhận size
        return ImageFont.load_default()


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(image_path) as src:
        im = ImageOps.exif_transpose(src).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, round(min(w, h) / 200))
    font = _font(max(12, round(min(w, h) / 40)))

    def _label(box_px, text, color, below: bool):
        x1, y1, x2, y2 = box_px
        l, t, r, b = draw.textbbox((0, 0), text, font=font)
        tw, th = r - l, b - t
        pad = max(2, width // 2)
        lh = th + 2 * pad
        # GOLD đặt trên cạnh trên, PRED dưới cạnh dưới để hai nhãn không đè nhau khi box gần trùng
        if below:
            y = y2 if y2 + lh <= h else y2 - lh
        else:
            y = y1 - lh if y1 - lh >= 0 else y1
        x = x1
        x = min(x, max(0, w - tw - 2 * pad))
        draw.rectangle([x, y, x + tw + 2 * pad, y + th + 2 * pad], fill=color)
        draw.text((x + pad - l, y + pad - t), text, fill=(255, 255, 255), font=font)

    for box, color, name, below in ((gold_box, GOLD_COLOR, "GOLD", False), (pred_box, PRED_COLOR, "PRED", True)):
        if not box:
            continue
        box_px = norm1000_to_pixels(box, w, h)
        draw.rectangle(box_px, outline=color, width=width)
        _label(box_px, name, color, below)

    if caption:
        l, t, r, b = draw.textbbox((0, 0), caption, font=font)
        pad = 6
        draw.rectangle([0, 0, r - l + 2 * pad, b - t + 2 * pad], fill=(0, 0, 0))
        draw.text((pad - l, pad - t), caption, fill=(255, 255, 255), font=font)

    im.save(out_path, format="PNG")
    return out_path

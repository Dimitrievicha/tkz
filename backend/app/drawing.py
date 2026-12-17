"""Рисование «маркеров улик» на изображении, кодирование картинок."""
import base64
import io
from typing import TYPE_CHECKING, List

from PIL import Image, ImageDraw, ImageFont

if TYPE_CHECKING:  # только для подсказок типов
    from .schemas import Detection

# «Чернила» для рамок: хорошо видны и на светлом, и на тёмном фоне
PALETTE = ["#d62828", "#1d6fd6", "#1f9d55", "#f77f00", "#8338ec", "#e5007d", "#00a6a6", "#7f5539"]


def color_hex(number: int) -> str:
    return PALETTE[(max(number, 1) - 1) % len(PALETTE)]


def _font(size: int):
    try:
        return ImageFont.load_default(size=size)  # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()


def draw_detections(image: Image.Image, detections: "List[Detection]") -> Image.Image:
    """Рамка + круглый номерной маркер, как на месте происшествия. Подписи — в интерфейсе."""
    out = image.copy()
    draw = ImageDraw.Draw(out)
    width = max(3, out.width // 250)
    font = _font(max(14, out.width // 40))
    r = max(12, out.width // 45)  # радиус маркера
    for d in detections:
        color = d.color or color_hex(d.number)
        b = d.bbox
        draw.rectangle([b.x1, b.y1, b.x2, b.y2], outline=color, width=width)
        cx, cy = max(r, b.x1), max(r, b.y1)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color, outline="white", width=2)
        text = str(d.number)
        l, t, rr, bb = draw.textbbox((0, 0), text, font=font)
        draw.text((cx - (rr - l) / 2 - l, cy - (bb - t) / 2 - t), text, fill="white", font=font)
    return out


def encode_jpeg(image: Image.Image, max_side: int = 0, quality: int = 88) -> bytes:
    img = image.convert("RGB")
    if max_side and max(img.size) > max_side:
        img = img.copy()
        img.thumbnail((max_side, max_side))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=quality)
    return buf.getvalue()


def image_to_base64(image: Image.Image) -> str:
    return base64.b64encode(encode_jpeg(image, quality=90)).decode("ascii")
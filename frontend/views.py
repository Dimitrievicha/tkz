import base64
import html
from datetime import datetime
from typing import Dict, List, Optional


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def pct(x: float) -> str:
    return f"{x * 100:.0f}%"


def fmt_date(iso: str) -> str:
    try:
        return datetime.fromisoformat(iso).strftime("%d.%m.%Y %H:%M")
    except ValueError:
        return iso


def data_uri(data: bytes, mime: str = "image/jpeg") -> str:
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def case_number(case_id: Optional[int]) -> str:
    return f"№ {case_id:04d}" if case_id else "НОВОЕ ДЕЛО"


def header() -> str:
    tape = "МЕСТО ПРОИСШЕСТВИЯ · НЕ ПЕРЕХОДИТЬ · " * 8
    return (
        '<div class="desk-header">'
        '<div class="desk-kicker">Отдел распознавания · секретно</div>'
        '<h1 class="desk-title">🔍 Стол детектива</h1>'
        '<div class="desk-sub">Загрузите снимок — следствие найдёт улики и заведёт дело в архиве</div>'
        f'<div class="tape">{tape}</div>'
        "</div>"
    )


def polaroid(data: bytes, caption: str, tilt: float = -1.2, mime: str = "image/jpeg") -> str:
    return (
        f'<div class="polaroid" style="--tilt:{tilt}deg">'
        f'<img src="{data_uri(data, mime)}" alt="{esc(caption)}"/>'
        f'<div class="cap">{esc(caption)}</div>'
        "</div>"
    )


def marked_photo(data: bytes, detections: List[dict], meta: dict) -> str:
    """Фото с рамками, где на номер можно нажать и увидеть, что найдено."""
    w, h = meta["width"], meta["height"]
    r = max(12, w // 45)  # тот же радиус, что в backend/app/drawing.py
    spots = []
    for d in detections:
        cx = max(r, d["bbox"]["x1"]) / w * 100
        cy = max(r, d["bbox"]["y1"]) / h * 100
        side = (" left" if cx > 55 else "") + (" up" if cy > 80 else "")
        name = esc(d.get("label_ru") or d["label"])
        spots.append(
            f'<details class="spot{side}" name="spot" style="left:{cx:.2f}%;top:{cy:.2f}%;width:{2 * r / w * 100:.2f}%">'
            f'<summary title="{name}"></summary>'
            f'<div class="tip">№{int(d["number"])} · {name} · {pct(d["confidence"])}</div></details>'
        )
    return (
        '<div class="polaroid marked" style="--tilt:0deg">'
        f'<div class="shot"><img src="{data_uri(data)}" alt="Улики отмечены"/>{"".join(spots)}</div>'
        '<div class="cap">Нажмите на номер</div>'
        "</div>"
    )


def note(text: str, tilt: float = 1.2) -> str:
    return f'<div class="sticky" style="--tilt:{tilt}deg">{esc(text)}</div>'


def summary_sentence(detections: List[dict]) -> str:
    if not detections:
        return "Улик не обнаружено. Попробуйте снизить порог улик или взять другой снимок."
    counts: Dict[str, int] = {}
    for d in detections:
        name = d.get("label_ru") or d["label"]
        counts[name] = counts.get(name, 0) + 1
    parts = [f"{n} ×{c}" if c > 1 else n for n, c in counts.items()]
    return f"Найдено улик: {len(detections)}. " + "; ".join(parts) + "."


def evidence_list(detections: List[dict]) -> str:
    if not detections:
        return ""
    cards = []
    for d in detections:
        color = esc(d.get("color", "#d62828"))
        conf = d["confidence"]
        lines = [f'<div class="ev-title">{esc(d.get("label_ru") or d["label"])}'
                 f'<span class="ev-conf">{pct(conf)}</span></div>']
        lines.append(f'<div class="bar"><span style="width:{conf * 100:.0f}%"></span></div>')
        cards.append(
            f'<div class="evidence" style="--c:{color}">'
            f'<div class="ev-num">{int(d.get("number", 0))}</div>'
            f'<div class="ev-body">{"".join(lines)}</div></div>'
        )
    return '<div class="ev-heading">Протокол осмотра · улики</div>' + "".join(cards)


def stats_strip(meta: dict) -> str:
    items = [
        ("Улик найдено", str(meta["count"])),
        ("Экспертиза, мс", f'{meta["inference_ms"]:.0f}'),
        ("Размер снимка", f'{meta["width"]}×{meta["height"]}'),
    ]
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="stat-v">{esc(v)}</div><div class="stat-k">{esc(k)}</div></div>' for k, v in items
    ) + "</div>"


def case_file(case_id: Optional[int], detections: List[dict], meta: dict,
              original: bytes, result: bytes, original_mime: str = "image/jpeg") -> str:
    """Папка с делом: два фото-полароида, штамп, статистика, заметка и протокол улик."""
    stamp = ('<div class="stamp">Дело раскрыто</div>' if detections
             else '<div class="stamp stamp-empty">Улик нет</div>')
    return (
        '<div class="folder">'
        f'<div class="folder-tab">ДЕЛО {esc(case_number(case_id))}</div>'
        '<div class="folder-body">'
        f"{stamp}"
        '<div class="photos">'
        f'{polaroid(original, "Вещдок", -1.6, original_mime)}'
        f'{marked_photo(result, detections, meta)}'
        "</div>"
        f"{stats_strip(meta)}"
        f'<div class="notes">{note(summary_sentence(detections))}</div>'
        f"{evidence_list(detections)}"
        "</div></div>"
    )


def evidence_only(original: bytes, mime: str = "image/jpeg") -> str:
    return (
        '<div class="folder"><div class="folder-tab">ВЕЩДОК</div><div class="folder-body">'
        f'<div class="photos">{polaroid(original, "Готов к осмотру", -1.4, mime)}</div>'
        "</div></div>"
    )


def archive_card(item: dict, thumb: Optional[bytes], tilt: float) -> str:
    img = (f'<img src="{data_uri(thumb)}" alt=""/>' if thumb else '<div class="no-thumb">нет фото</div>')
    chips = "".join(f'<span class="chip">{esc(n)}{f" ×{c}" if c > 1 else ""}</span>' for n, c in item["labels"].items())
    if not chips:
        chips = '<span class="chip chip-empty">улик нет</span>'
    return (
        f'<div class="arch-card" style="--tilt:{tilt}deg"><div class="pin"></div>{img}'
        f'<div class="arch-no">ДЕЛО {esc(case_number(item["id"]))}</div>'
        f'<div class="arch-meta">{esc(fmt_date(item["created_at"]))} · {esc(item["filename"])}</div>'
        f'<div class="chips">{chips}</div></div>'
    )


def empty_archive() -> str:
    return note("Архив пуст. Первое дело появится здесь после расследования.", -1.5)
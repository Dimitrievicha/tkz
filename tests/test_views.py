"""Тесты HTML-компонентов интерфейса (Streamlit не нужен)."""
from frontend import views

DOG = {"number": 1, "label": "dog", "label_ru": "Собака", "confidence": 0.94, "color": "#d62828", "bbox": {"x1": 10, "y1": 10, "x2": 50, "y2": 60}}
META = {"count": 1, "inference_ms": 50.0, "width": 100, "height": 80}


def test_summary_sentence():
    assert "Собака" in views.summary_sentence([DOG])
    assert "×2" in views.summary_sentence([DOG, {**DOG, "number": 2}])
    assert "не обнаружено" in views.summary_sentence([])


def test_case_file_contains_evidence_and_stamp():
    html = views.case_file(7, [DOG], META, b"orig", b"res")
    assert "ДЕЛО № 0007" in html and "Дело раскрыто" in html
    assert "Протокол осмотра" in html and "Собака" in html and "94%" in html
    assert "\n\n" not in html  # пустые строки ломают Markdown в Streamlit


def test_empty_case_gets_empty_stamp():
    html = views.case_file(None, [], {**META, "count": 0}, b"o", b"r")
    assert "Улик нет" in html and "НОВОЕ ДЕЛО" in html


def test_user_text_is_escaped():
    item = {"id": 1, "created_at": "2026-12-16T10:00:00", "filename": "<script>alert(1)</script>.jpg",
            "labels": {"<b>x</b>": 2}}
    html = views.archive_card(item, None, 0)
    assert "<script>" not in html and "<b>x</b>" not in html
    assert "&lt;script&gt;" in html
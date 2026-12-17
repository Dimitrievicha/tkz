import os
import sys

import streamlit as st

sys.path.insert(0, os.path.dirname(__file__))

import api_client  # noqa: E402
import views  # noqa: E402
from style import CSS  # noqa: E402

st.set_page_config(page_title="Стол детектива", page_icon="🔍", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(views.header(), unsafe_allow_html=True)

PAGE = 12
TILTS = [-1.6, 1.2, -0.7, 1.8, -1.2, 0.8]

with st.sidebar:
    st.header("Лаборатория")
    api_url = st.text_input("Адрес API", os.getenv("API_URL", "http://localhost:8000"))
    health = api_client.check_health(api_url)
    conf = st.slider(
        "Порог улик (уверенность)", 0.05, 0.95, float((health or {}).get("default_conf", 0.25)), 0.05,
        help="Чем выше порог, тем меньше ложных находок, но можно пропустить слабые улики. "
             "Низкий порог не научит модель новым объектам: она начнёт угадывать то, чего не знает.",
    )
    if health:
        st.success("Связь с лабораторией есть")
        st.caption(f"Детектор: {health['model']}")
        if health.get("open_vocab"):
            st.caption(f"Режим: поиск по словарю ({health.get('vocab_size', 0)} слов)")
        else:
            st.caption("Режим: 80 классов COCO")
    else:
        st.error("Лаборатория не отвечает. Запустите backend.")


@st.cache_data(show_spinner=False, max_entries=256)
def cached_thumb(url: str, case_id: int):
    try:
        return api_client.history_image(url, case_id, "thumb")
    except Exception:
        return None


tab_new, tab_archive = st.tabs(["🕵️ Новое дело", "🗂 Архив дел"])

with tab_new:
    uploaded = st.file_uploader("Положите снимок на стол", type=["jpg", "jpeg", "png", "webp", "bmp"])
    if not uploaded:
        st.markdown('<div class="hint">↑ Перетащите фото в рамку — например, стол с предметами или улицу с машинами</div>',
                    unsafe_allow_html=True)
    else:
        content = uploaded.getvalue()
        mime = uploaded.type or "image/jpeg"
        key = (uploaded.name, len(content))

        if st.button("🔎 Начать расследование", type="primary", disabled=health is None):
            with st.spinner("Эксперты изучают улики…"):
                try:
                    result = api_client.detect(api_url, uploaded.name, content, mime, conf)
                except Exception as exc:  # показываем ошибку пользователю
                    st.error(str(exc))
                    st.stop()
            st.session_state["case"] = {"key": key, "result": result, "original": content, "mime": mime}

        case = st.session_state.get("case")
        if case and case["key"] == key:
            r = case["result"]
            st.markdown(
                views.case_file(r.get("case_id"), r["detections"], r, case["original"],
                                api_client.decode_image(r["image_base64"]), case["mime"]),
                unsafe_allow_html=True,
            )
            if r.get("case_id"):
                st.caption(f"Дело сохранено в архив под номером {views.case_number(r['case_id'])}.")
        else:
            st.markdown(views.evidence_only(content, mime), unsafe_allow_html=True)

with tab_archive:
    st.markdown('<div class="section-title">Архив дел</div>', unsafe_allow_html=True)
    if health is None:
        st.info("Архив хранится на сервере. Запустите backend, чтобы его открыть.")
        st.stop()

    top1, top2, top3 = st.columns([1, 1, 3])
    if top1.button("🔄 Обновить"):
        st.rerun()
    with top2.popover("🗑 Очистить архив"):
        st.write("Все дела будут удалены безвозвратно.")
        if st.button("Да, очистить всё", type="primary"):
            api_client.history_clear(api_url)
            st.session_state.pop("opened", None)
            st.rerun()

    opened = st.session_state.get("opened")
    if opened:
        try:
            detail = api_client.history_get(api_url, opened)
            st.markdown(
                views.case_file(
                    detail["id"], detail["detections"], detail,
                    api_client.history_image(api_url, opened, "original"),
                    api_client.history_image(api_url, opened, "result"),
                ),
                unsafe_allow_html=True,
            )
        except Exception as exc:
            st.warning(f"Не удалось открыть дело: {exc}")
        if st.button("✖ Закрыть дело"):
            st.session_state.pop("opened", None)
            st.rerun()

    limit = st.session_state.get("hist_limit", PAGE)
    try:
        items = api_client.history_list(api_url, limit=limit + 1)
    except Exception as exc:
        st.error(str(exc))
        items = []
    more = len(items) > limit
    items = items[:limit]

    if not items:
        st.markdown(views.empty_archive(), unsafe_allow_html=True)
    cols = st.columns(3)
    for n, item in enumerate(items):
        with cols[n % 3]:
            st.markdown(views.archive_card(item, cached_thumb(api_url, item["id"]), TILTS[n % len(TILTS)]),
                        unsafe_allow_html=True)
            b1, b2 = st.columns(2)
            if b1.button("📂 Открыть", key=f"open_{item['id']}", use_container_width=True):
                st.session_state["opened"] = item["id"]
                st.rerun()
            if b2.button("🗑 Удалить", key=f"del_{item['id']}", use_container_width=True):
                api_client.history_delete(api_url, item["id"])
                if st.session_state.get("opened") == item["id"]:
                    st.session_state.pop("opened", None)
                st.rerun()
    if more and st.button("Показать ещё дела"):
        st.session_state["hist_limit"] = limit + PAGE
        st.rerun()
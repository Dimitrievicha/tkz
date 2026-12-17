from PIL import Image

from backend.app.history import HistoryStore


def _store_case(store, label="dog"):
    img = Image.new("RGB", (200, 100), "white")
    det = {"label": label, "label_ru": "Собака"}
    return store.add("pic.jpg", 0.25, 12.5, [det], img, img)


def test_add_get_list(tmp_path):
    store = HistoryStore(tmp_path)
    a, b = _store_case(store), _store_case(store)
    assert (a, b) == (1, 2)
    assert [i["id"] for i in store.list()] == [2, 1]
    item = store.get(1)
    assert item["labels"] == {"Собака": 1} and item["count"] == 1
    assert store.image_path(1, "thumb").exists()
    assert store.image_path(1, "bogus") is None


def test_delete_and_clear_remove_files(tmp_path):
    store = HistoryStore(tmp_path)
    _store_case(store), _store_case(store)
    path = store.image_path(1, "result")
    assert store.delete(1) and not path.exists() and store.get(1) is None
    assert store.delete(1) is False
    assert store.clear() == 1 and store.list() == []


def test_survives_restart(tmp_path):
    _store_case(HistoryStore(tmp_path))
    assert HistoryStore(tmp_path).get(1) is not None
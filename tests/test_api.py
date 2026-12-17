import io

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from backend.app.history import HistoryStore
from backend.app.main import app, get_detector, get_history
from backend.app.schemas import BBox, Detection


class FakeDetector:
    model_name = "fake.pt"
    open_vocab = False
    vocab_size = 0

    def load(self):
        pass

    def detect(self, image, conf):
        return [Detection(number=1, class_id=16, label="dog", label_ru="Собака", confidence=0.9,
                          bbox=BBox(x1=5, y1=5, x2=50, y2=50), color="#d62828")]


@pytest.fixture()
def client(tmp_path):
    store = HistoryStore(tmp_path)
    app.dependency_overrides[get_detector] = lambda: FakeDetector()
    app.dependency_overrides[get_history] = lambda: store
    yield TestClient(app)
    app.dependency_overrides.clear()


def _png() -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (100, 80), "white").save(buf, format="PNG")
    return buf.getvalue()


def _post(client, **params):
    return client.post("/detect", params=params, files={"file": ("a.png", _png(), "image/png")})


def test_health(client):
    body = client.get("/health").json()
    assert body["status"] == "ok" and body["open_vocab"] is False and body["default_conf"] == 0.25


def test_detect_ok(client):
    r = _post(client)
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == 1 and body["detections"][0]["label"] == "dog"
    assert body["image_base64"] and body["case_id"] == 1


def test_wrong_type(client):
    r = client.post("/detect", files={"file": ("a.txt", b"hi", "text/plain")})
    assert r.status_code == 415


def test_broken_image(client):
    r = client.post("/detect", files={"file": ("a.png", b"not-an-image", "image/png")})
    assert r.status_code == 400


def test_history_flow(client):
    _post(client)
    _post(client, save=False)  # в архив не попадает
    _post(client)

    items = client.get("/history").json()
    assert [i["id"] for i in items] == [2, 1]  # новые сверху
    assert items[0]["labels"] == {"Собака": 1}

    assert client.get("/history/1").json()["detections"][0]["label"] == "dog"
    for kind in ("original", "result", "thumb"):
        r = client.get("/history/1/image", params={"kind": kind})
        assert r.status_code == 200 and r.headers["content-type"] == "image/jpeg"

    assert client.delete("/history/1").status_code == 200
    assert client.get("/history/1").status_code == 404
    assert client.delete("/history").json() == {"deleted": 1}
    assert client.get("/history").json() == []
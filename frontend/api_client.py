"""Клиент к REST API (отделён от интерфейса)."""
import base64
from typing import List, Optional

import requests


def check_health(api_url: str) -> Optional[dict]:
    try:
        r = requests.get(f"{api_url}/health", timeout=3)
        r.raise_for_status()
        return r.json()
    except requests.RequestException:
        return None


def _raise(r: requests.Response) -> None:
    if r.status_code >= 400:
        is_json = r.headers.get("content-type", "").startswith("application/json")
        detail = r.json().get("detail", r.text) if is_json else r.text
        raise RuntimeError(f"Ошибка API ({r.status_code}): {detail}")


def detect(api_url: str, file_name: str, content: bytes, mime: str, conf: float) -> dict:
    r = requests.post(
        f"{api_url}/detect",
        params={"conf": conf, "return_image": True, "save": True},
        files={"file": (file_name, content, mime)},
        timeout=120,
    )
    _raise(r)
    return r.json()


def decode_image(b64: str) -> bytes:
    return base64.b64decode(b64)


# ----------------------------- архив дел -----------------------------
def history_list(api_url: str, limit: int = 12, offset: int = 0) -> List[dict]:
    r = requests.get(f"{api_url}/history", params={"limit": limit, "offset": offset}, timeout=10)
    _raise(r)
    return r.json()


def history_get(api_url: str, case_id: int) -> dict:
    r = requests.get(f"{api_url}/history/{case_id}", timeout=10)
    _raise(r)
    return r.json()


def history_image(api_url: str, case_id: int, kind: str = "result") -> bytes:
    r = requests.get(f"{api_url}/history/{case_id}/image", params={"kind": kind}, timeout=15)
    _raise(r)
    return r.content


def history_delete(api_url: str, case_id: int) -> None:
    _raise(requests.delete(f"{api_url}/history/{case_id}", timeout=10))


def history_clear(api_url: str) -> None:
    _raise(requests.delete(f"{api_url}/history", timeout=10))
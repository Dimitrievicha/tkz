"""Архив дел: история распознаваний в SQLite + картинки на диске."""
import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from PIL import Image

from .drawing import encode_jpeg

KINDS = {"original": "original", "result": "result", "thumb": "thumb"}


class HistoryStore:
    def __init__(self, base_dir):
        self.base = Path(base_dir)
        self.img_dir = self.base / "images"
        self.img_dir.mkdir(parents=True, exist_ok=True)
        self.db_path = self.base / "history.db"
        with self._conn() as c:
            c.execute(
                """CREATE TABLE IF NOT EXISTS cases (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL, filename TEXT NOT NULL,
                    conf REAL NOT NULL, fine INTEGER NOT NULL,
                    width INTEGER NOT NULL, height INTEGER NOT NULL,
                    inference_ms REAL NOT NULL, detections TEXT NOT NULL)"""
            )

    def _conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _path(self, case_id: int, kind: str) -> Path:
        return self.img_dir / f"{case_id}_{KINDS[kind]}.jpg"

    def add(self, filename: str, conf: float, inference_ms: float,
            detections: List[dict], original: Image.Image, result: Image.Image) -> int:
        with self._conn() as c:
            cur = c.execute(
                "INSERT INTO cases (created_at, filename, conf, fine, width, height, inference_ms, detections)"
                " VALUES (?,?,?,?,?,?,?,?)",
                (datetime.now().isoformat(timespec="seconds"), filename[:200], conf, 0,  # fine=0: колонка осталась от старой версии
                 original.width, original.height, inference_ms, json.dumps(detections, ensure_ascii=False)),
            )
            case_id = int(cur.lastrowid)
        self._path(case_id, "original").write_bytes(encode_jpeg(original, max_side=1600))
        self._path(case_id, "result").write_bytes(encode_jpeg(result, max_side=1600))
        self._path(case_id, "thumb").write_bytes(encode_jpeg(result, max_side=360, quality=80))
        return case_id

    @staticmethod
    def _row_to_dict(row: sqlite3.Row, with_detections: bool = False) -> dict:
        dets = json.loads(row["detections"])
        labels: Dict[str, int] = {}
        for d in dets:
            name = d.get("label_ru") or d["label"]
            labels[name] = labels.get(name, 0) + 1
        item = {
            "id": row["id"], "created_at": row["created_at"], "filename": row["filename"],
            "conf": row["conf"], "count": len(dets),
            "inference_ms": row["inference_ms"], "width": row["width"], "height": row["height"],
            "labels": labels,
        }
        if with_detections:
            item["detections"] = dets
        return item

    def list(self, limit: int = 12, offset: int = 0) -> List[dict]:
        with self._conn() as c:
            rows = c.execute("SELECT * FROM cases ORDER BY id DESC LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [self._row_to_dict(r) for r in rows]

    def get(self, case_id: int) -> Optional[dict]:
        with self._conn() as c:
            row = c.execute("SELECT * FROM cases WHERE id = ?", (case_id,)).fetchone()
        return self._row_to_dict(row, with_detections=True) if row else None

    def image_path(self, case_id: int, kind: str) -> Optional[Path]:
        if kind not in KINDS:
            return None
        p = self._path(case_id, kind)
        return p if p.exists() else None

    def _remove_files(self, case_id: int) -> None:
        for kind in KINDS:
            self._path(case_id, kind).unlink(missing_ok=True)

    def delete(self, case_id: int) -> bool:
        with self._conn() as c:
            deleted = c.execute("DELETE FROM cases WHERE id = ?", (case_id,)).rowcount > 0
        if deleted:
            self._remove_files(case_id)
        return deleted

    def clear(self) -> int:
        with self._conn() as c:
            ids = [r["id"] for r in c.execute("SELECT id FROM cases").fetchall()]
            c.execute("DELETE FROM cases")
        for i in ids:
            self._remove_files(i)
        return len(ids)
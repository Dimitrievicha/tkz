
import io
import time
from contextlib import asynccontextmanager
from functools import lru_cache
from typing import List

from fastapi import Depends, FastAPI, File, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from PIL import Image, ImageOps, UnidentifiedImageError

from .config import settings
from .detector import ObjectDetector
from .drawing import draw_detections, image_to_base64
from .history import HistoryStore
from .schemas import DetectionResponse, HistoryDetail, HistoryItem


@lru_cache
def get_detector() -> ObjectDetector:
    return ObjectDetector(settings.model_name, settings.imgsz, settings.iou, settings.vocab, settings.fallback_model)


@lru_cache
def get_history() -> HistoryStore:
    return HistoryStore(settings.history_dir)


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_detector().load()  # прогреваем модель, чтобы первый запрос не был долгим
    yield


app = FastAPI(title="Detective Desk — Object Detection API", version="2.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health(detector: ObjectDetector = Depends(get_detector)) -> dict:
    open_vocab = bool(getattr(detector, "open_vocab", False))
    return {
        "status": "ok",
        "model": getattr(detector, "model_name", settings.model_name),
        "open_vocab": open_vocab,  # True — YOLO-World (ищет по списку слов)
        "vocab_size": getattr(detector, "vocab_size", 0),
        "default_conf": settings.default_conf(open_vocab),
        "imgsz": settings.imgsz,
    }


@app.post("/detect", response_model=DetectionResponse)
async def detect(
    file: UploadFile = File(..., description="Изображение JPEG/PNG/WEBP/BMP"),
    conf: float = Query(0.25, ge=0.01, le=1.0, description="Порог уверенности"),
    return_image: bool = Query(True, description="Вернуть картинку с рамками"),
    save: bool = Query(True, description="Сохранить дело в архив"),
    detector: ObjectDetector = Depends(get_detector),
    history: HistoryStore = Depends(get_history),
) -> DetectionResponse:
    if file.content_type not in settings.allowed_types:
        raise HTTPException(415, f"Неподдерживаемый тип файла: {file.content_type}")

    data = await file.read()
    if len(data) > settings.max_file_mb * 1024 * 1024:
        raise HTTPException(413, f"Файл больше {settings.max_file_mb} МБ")

    try:
        image = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")
    except (UnidentifiedImageError, OSError):
        raise HTTPException(400, "Не удалось прочитать изображение")

    start = time.perf_counter()
    detections = detector.detect(image, conf)
    elapsed_ms = round((time.perf_counter() - start) * 1000, 1)

    annotated = draw_detections(image, detections)
    case_id = None
    if save:
        case_id = history.add(
            file.filename or "image", conf, elapsed_ms,
            [d.model_dump() for d in detections], image, annotated,
        )

    return DetectionResponse(
        width=image.width,
        height=image.height,
        count=len(detections),
        inference_ms=elapsed_ms,
        detections=detections,
        image_base64=image_to_base64(annotated) if return_image else None,
        case_id=case_id,
    )


@app.get("/history", response_model=List[HistoryItem])
def history_list(
    limit: int = Query(12, ge=1, le=100),
    offset: int = Query(0, ge=0),
    history: HistoryStore = Depends(get_history),
):
    return history.list(limit, offset)


@app.get("/history/{case_id}", response_model=HistoryDetail)
def history_get(case_id: int, history: HistoryStore = Depends(get_history)):
    item = history.get(case_id)
    if item is None:
        raise HTTPException(404, "Дело не найдено")
    return item


@app.get("/history/{case_id}/image")
def history_image(
    case_id: int,
    kind: str = Query("result", pattern="^(original|result|thumb)$"),
    history: HistoryStore = Depends(get_history),
):
    path = history.image_path(case_id, kind)
    if path is None:
        raise HTTPException(404, "Изображение не найдено")
    return FileResponse(path, media_type="image/jpeg")


@app.delete("/history/{case_id}")
def history_delete(case_id: int, history: HistoryStore = Depends(get_history)) -> dict:
    if not history.delete(case_id):
        raise HTTPException(404, "Дело не найдено")
    return {"deleted": case_id}


@app.delete("/history")
def history_clear(history: HistoryStore = Depends(get_history)) -> dict:
    return {"deleted": history.clear()}

@app.get("/health")
def health(detector: ObjectDetector = Depends(get_detector)) -> dict:
    open_vocab = bool(getattr(detector, "open_vocab", False))
    return {
        "status": "ok",
        "model": getattr(detector, "model_name", settings.model_name),
        "open_vocab": open_vocab,
        "fallback": bool(getattr(detector, "fallback", False)),   # ← добавили
        "vocab_size": getattr(detector, "vocab_size", 0),
        "default_conf": settings.default_conf(open_vocab),
        "imgsz": settings.imgsz,
    }
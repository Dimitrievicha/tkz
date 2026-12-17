"""Pydantic-схемы ответов API."""
from typing import Dict, List, Optional

from pydantic import BaseModel


class BBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float


class Detection(BaseModel):
    number: int = 0  # номер «улики» (так же подписан на картинке)
    class_id: int
    label: str  # название класса (по-английски)
    label_ru: str = ""  # название для показа пользователю
    confidence: float
    bbox: BBox
    color: str = "#d62828"  # цвет рамки/номера


class DetectionResponse(BaseModel):
    width: int
    height: int
    count: int
    inference_ms: float
    detections: List[Detection]
    image_base64: Optional[str] = None  # картинка с рамками (JPEG)
    case_id: Optional[int] = None  # номер дела в архиве (None, если не сохраняли)


class HistoryItem(BaseModel):
    id: int
    created_at: str
    filename: str
    conf: float
    count: int
    inference_ms: float
    width: int
    height: int
    labels: Dict[str, int] = {}  # {"Собака": 2, "Человек": 1}


class HistoryDetail(HistoryItem):
    detections: List[Detection]
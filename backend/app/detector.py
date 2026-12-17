import logging
from typing import List

from PIL import Image

from . import translations
from .drawing import color_hex
from .schemas import BBox, Detection
from .vocabulary import parse_vocab, ru_map

log = logging.getLogger(__name__)


class ObjectDetector:
    def __init__(self, model_name: str, imgsz: int = 960, iou: float = 0.5, vocab: str = "",
                 fallback_model: str = "yolov8m.pt"):
        self.model_name = model_name
        self.imgsz = imgsz
        self.iou = iou
        self.vocab_text = vocab
        self.fallback_model = fallback_model
        self.open_vocab = any(k in model_name.lower() for k in ("world", "yoloe"))
        self.vocab_size = 0
        self.fallback = False          # True, если open-vocab не загрузилась и ушли на COCO
        self._model = None

    def _load_world(self):
        from ultralytics import YOLOE, YOLOWorld

        vocab = parse_vocab(self.vocab_text)
        names = [en for en, _ in vocab]  # задаём, что искать

        if "yoloe" in self.model_name.lower():
            # YOLOE требует text-эмбеддинги вместе со списком классов
            model = YOLOE(self.model_name)
            model.set_classes(names, model.get_text_pe(names))
        else:
            model = YOLOWorld(self.model_name)
            model.set_classes(names)

        translations.EXTRA_RU.update(ru_map(vocab))
        self.vocab_size = len(vocab)
        return model

    def load(self) -> None:
        if self._model is not None:
            return
        if self.open_vocab:
            try:
                self._model = self._load_world()
                return
            except Exception as exc:  # нет сети / git / CLIP — не роняем сервис
                log.warning("YOLO-World/YOLOE не загрузилась (%s). Работаем на %s.", exc, self.fallback_model)
                self.model_name, self.open_vocab = self.fallback_model, False
                self.vocab_size = 0
                self.fallback = True
        from ultralytics import YOLO  # импорт здесь, чтобы тесты работали без torch

        self._model = YOLO(self.model_name)  # при первом запуске скачает веса

    def detect(self, image: Image.Image, conf: float) -> List[Detection]:
        self.load()
        result = self._model.predict(image, conf=conf, iou=self.iou, imgsz=self.imgsz, verbose=False)[0]
        names = result.names
        raw = []
        for box in result.boxes:
            x1, y1, x2, y2 = (float(v) for v in box.xyxy[0].tolist())
            raw.append((int(box.cls[0]), round(float(box.conf[0]), 4), BBox(x1=x1, y1=y1, x2=x2, y2=y2)))
        raw.sort(key=lambda t: t[1], reverse=True)  # самые достоверные улики — первыми

        return [
            Detection(
                number=n, class_id=cls_id, label=names[cls_id], label_ru=translations.label_ru(names[cls_id]),
                confidence=confidence, bbox=bbox, color=color_hex(n),
            )
            for n, (cls_id, confidence, bbox) in enumerate(raw, start=1)
        ]
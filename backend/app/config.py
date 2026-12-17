"""Настройки приложения (читаются из переменных окружения)."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    # Модель-детектор. Варианты:
    #   yolov8n.pt / yolov8s.pt / yolov8m.pt / yolov8l.pt / yolov8x.pt — 80 классов COCO (n — самая слабая, x — самая точная)
    #   yolov8s-worldv2.pt / yolov8m-worldv2.pt / yolov8l-worldv2.pt — YOLO-World: ищет ЛЮБЫЕ объекты из вашего списка слов
    model_name: str = os.getenv("MODEL_NAME", "yoloe-26l-seg.pt")
    # Запасная модель, если YOLO-World не удалось загрузить (нет сети, нет git и т.п.)
    fallback_model: str = os.getenv("FALLBACK_MODEL", "yolov8m.pt")
    # Размер, до которого модель масштабирует картинку. Больше — лучше видны мелкие объекты, но медленнее.
    imgsz: int = int(os.getenv("IMGSZ", "960"))
    # Порог перекрытия для подавления дублей (NMS): меньше — меньше повторных рамок на одном объекте
    iou: float = float(os.getenv("IOU", "0.5"))
    # Порог уверенности по умолчанию. Если не задан: 0.25 для COCO-моделей и 0.15 для YOLO-World
    conf_env: str = os.getenv("DEFAULT_CONF", "")
    # Словарь для YOLO-World: "hat,frame,bag" или с русскими названиями "hat:шляпа,frame:рамка". Пусто — список по умолчанию.
    vocab: str = os.getenv("VOCAB", "")
    max_file_mb: int = int(os.getenv("MAX_FILE_MB", "10"))
    allowed_types: tuple = ("image/jpeg", "image/png", "image/webp", "image/bmp")

    # Архив дел (история распознаваний)
    history_dir: str = os.getenv("HISTORY_DIR", "data")

    def default_conf(self, open_vocab: bool) -> float:
        if self.conf_env:
            return float(self.conf_env)
        return 0.2 if open_vocab else 0.25


settings = Settings()
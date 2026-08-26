import numpy as np
from rapidocr_onnxruntime import RapidOCR


class OCREngine:
    def __init__(self, lang: str = "ch", use_gpu: bool = False):
        self.ocr = RapidOCR()

    def recognize(self, image: np.ndarray) -> dict:
        result, _ = self.ocr(image)

        if not result:
            return {"text": "", "confidence": 0.0}

        texts = []
        confidences = []

        for line in result:
            texts.append(line[1])
            confidences.append(line[2])

        return {
            "text": "\n".join(texts),
            "confidence": float(np.mean(confidences)),
        }

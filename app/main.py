import os
import time
from io import BytesIO

import numpy as np
from fastapi import FastAPI, File, HTTPException, UploadFile, Depends, Header
from PIL import Image

from app.models import OCRResponse
from app.ocr import OCREngine


API_KEY = os.getenv("API_KEY")


def verify_api_key(authorization: str = Header(None)):
    if not API_KEY:
        return
    if not authorization or authorization != f"Bearer {API_KEY}":
        raise HTTPException(status_code=401, detail="无效的 API 密钥")


app = FastAPI(title="OCR API", version="1.0.0")
engine = OCREngine(lang="ch")

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"}


@app.post("/v1/ocr", response_model=OCRResponse)
async def ocr(file: UploadFile = File(...), _=Depends(verify_api_key)):
    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"不支持的文件类型: {ext}")

    start = time.time()

    content = await file.read()
    if len(content) > 20 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="文件不能超过20MB")

    try:
        image = Image.open(BytesIO(content)).convert("RGB")
        image_np = np.array(image)
    except Exception:
        raise HTTPException(status_code=400, detail="无法解析图片")

    result = engine.recognize(image_np)

    return OCRResponse(
        success=True,
        text=result["text"],
        confidence=result["confidence"],
        processing_time=round(time.time() - start, 3),
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8000")))

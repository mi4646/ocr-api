from pydantic import BaseModel


class OCRResponse(BaseModel):
    success: bool
    text: str
    confidence: float
    processing_time: float

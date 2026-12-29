"""Python modellerini HTTP ile sunar. İş mantığı projects/ içindedir.

Çalıştır: uv run uvicorn ml_api.main:app --port 8000
"""

from typing import Literal

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import JSONResponse
from PIL import UnidentifiedImageError
from pydantic import BaseModel, Field

from dokuman_sohbet import predict as rag
from goruntu_tanima import invoice
from goruntu_tanima import predict as vision
from metin_siniflandirma import predict as text_classifier
from ortak.ollama import OllamaError
from sayisal_tahmin import predict as sales

MAX_UPLOAD = 5 * 1024 * 1024

app = FastAPI(title="Yapay Zeka Eğitimi - Model Servisi")


class ClassifyRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)
    method: Literal["tfidf", "embedding"] = "embedding"


class ForecastRequest(BaseModel):
    days: int = Field(default=14, ge=1, le=90)
    campaign_days: list[int] = Field(default_factory=list)


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


@app.exception_handler(FileNotFoundError)
def not_trained(_: Request, error: FileNotFoundError):
    return JSONResponse({"detail": str(error)}, status_code=503)


@app.exception_handler(OllamaError)
def ollama_failed(_: Request, error: OllamaError):
    return JSONResponse({"detail": str(error)}, status_code=502)


def read_image(file: UploadFile) -> bytes:
    content = file.file.read(MAX_UPLOAD + 1)
    if len(content) > MAX_UPLOAD:
        raise HTTPException(413, "Dosya 5 MB'den büyük")
    return content


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/text/classify")
def classify(body: ClassifyRequest):
    return text_classifier.predict(body.text, body.method)


@app.post("/sales/forecast")
def forecast(body: ForecastRequest):
    return {"forecast": sales.forecast(body.days, body.campaign_days)}


@app.get("/sales/anomalies")
def anomalies():
    return {"anomalies": sales.anomalies()}


@app.post("/vision/classify")
def classify_image(file: UploadFile = File(...)):
    try:
        return vision.predict(read_image(file))
    except UnidentifiedImageError as error:
        raise HTTPException(400, "Geçerli bir resim dosyası değil") from error


@app.post("/vision/invoice")
def read_invoice(file: UploadFile = File(...)):
    return invoice.read_invoice(read_image(file))


@app.post("/rag/ask")
def ask(body: AskRequest):
    return rag.answer(body.question)

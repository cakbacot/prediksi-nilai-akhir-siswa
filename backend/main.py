"""FastAPI application for Prediksi Nilai Akhir Siswa (Part 3)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.predictor import StudentScorePredictor
from backend.schemas import PredictionResponse, StudentFeaturesRequest

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(
    title="Prediksi Nilai Akhir Siswa API",
    description=(
        "REST API untuk memprediksi nilai akhir siswa (Exam_Score) menggunakan model "
        "Ridge Regression (.pkl & .pth). Status: Under Maintenance (Part 3)."
    ),
    version="0.3.0-part3",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@lru_cache(maxsize=1)
def get_predictor() -> StudentScorePredictor:
    return StudentScorePredictor()


@app.get("/api/health")
def health_check() -> dict[str, str]:
    """Health check endpoint."""
    predictor = get_predictor()
    return {
        "status": "ok",
        "phase": "Part 3 (Under Maintenance)",
        "model": predictor.metadata.get("model_name", "Ridge Regression"),
    }


@app.get("/api/metadata")
def get_metadata() -> dict[str, Any]:
    """Return model metadata, feature schema, and Part 2 evaluation metrics."""
    return get_predictor().metadata


@app.post("/api/predict", response_model=PredictionResponse)
def predict_score(payload: StudentFeaturesRequest) -> PredictionResponse:
    """Predict student final exam score using .pkl or .pth model."""
    return get_predictor().predict(payload)


if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def serve_frontend() -> FileResponse:
    """Serve the Vue.js single-page application."""
    return FileResponse(FRONTEND_DIR / "index.html")

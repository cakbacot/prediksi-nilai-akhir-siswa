"""Pydantic schemas for the Student Final Score Prediction API."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class StudentFeaturesRequest(BaseModel):
    """Input payload matching the 19 features of StudentPerformanceFactors."""

    Hours_Studied: int = Field(..., ge=0, le=60, description="Jam belajar per minggu")
    Attendance: int = Field(..., ge=0, le=100, description="Persentase kehadiran (%)")
    Parental_Involvement: Literal["Low", "Medium", "High"]
    Access_to_Resources: Literal["Low", "Medium", "High"]
    Extracurricular_Activities: Literal["No", "Yes"]
    Sleep_Hours: int = Field(..., ge=0, le=24, description="Jam tidur per hari")
    Previous_Scores: int = Field(..., ge=0, le=100, description="Skor ujian sebelumnya (0-100)")
    Motivation_Level: Literal["Low", "Medium", "High"]
    Internet_Access: Literal["No", "Yes"]
    Tutoring_Sessions: int = Field(..., ge=0, le=20, description="Jumlah sesi bimbingan tambahan")
    Family_Income: Literal["Low", "Medium", "High"]
    Teacher_Quality: Literal["Low", "Medium", "High"]
    School_Type: Literal["Public", "Private"]
    Peer_Influence: Literal["Negative", "Neutral", "Positive"]
    Physical_Activity: int = Field(..., ge=0, le=20, description="Aktivitas fisik (jam/minggu)")
    Learning_Disabilities: Literal["No", "Yes"]
    Parental_Education_Level: Literal["High School", "College", "Postgraduate"]
    Distance_from_Home: Literal["Near", "Moderate", "Far"]
    Gender: Literal["Male", "Female"]
    engine: Literal["pkl", "pth"] = Field(
        default="pkl",
        description="Engine inferensi: 'pkl' (scikit-learn) atau 'pth' (PyTorch)",
    )


class PredictionResponse(BaseModel):
    """Prediction output returned to the Vue.js UI and API clients."""

    predicted_score: float = Field(..., description="Prediksi nilai akhir siswa (0-100)")
    category: Literal["Baik", "Perlu Bimbingan", "Berisiko Tinggi"]
    recommendation: str
    engine_used: Literal["pkl", "pth"]
    model_name: str

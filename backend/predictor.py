"""Model loader and inference engine supporting both .pkl (scikit-learn) and .pth (PyTorch)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from backend.schemas import PredictionResponse, StudentFeaturesRequest

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"


class LinearRegressionTorch(nn.Module):
    """PyTorch linear layer matching scikit-learn Ridge Regression weights."""

    def __init__(self, in_features: int) -> None:
        super().__init__()
        self.linear = nn.Linear(in_features, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.linear(x).squeeze(-1)


class StudentScorePredictor:
    """Loads .pkl and .pth artifacts and runs consistent inference."""

    def __init__(self, models_dir: Path = MODELS_DIR) -> None:
        self.models_dir = models_dir
        self.pkl_path = models_dir / "ridge_model.pkl"
        self.pth_path = models_dir / "ridge_model.pth"
        self.meta_path = models_dir / "model_metadata.json"

        self.metadata: dict[str, Any] = json.loads(self.meta_path.read_text(encoding="utf-8"))
        self.pkl_pipeline = joblib.load(self.pkl_path)

        # Load PyTorch checkpoint safely
        checkpoint = torch.load(self.pth_path, map_location="cpu", weights_only=False)
        self.pth_checkpoint = checkpoint
        self.torch_model = LinearRegressionTorch(int(checkpoint["in_features"]))
        self.torch_model.load_state_dict(checkpoint["model_state_dict"])
        self.torch_model.eval()

    def _clip_numerical(self, payload_dict: dict[str, Any]) -> dict[str, Any]:
        """Apply IQR capping bounds learned during Part 2 preprocessing."""
        clipped = dict(payload_dict)
        bounds = self.metadata.get("iqr_bounds", {})
        for col, b in bounds.items():
            if col in clipped:
                clipped[col] = float(np.clip(clipped[col], b["lower"], b["upper"]))
        return clipped

    def _predict_pkl(self, features: dict[str, Any]) -> float:
        df = pd.DataFrame([features])
        pred = float(self.pkl_pipeline.predict(df)[0])
        return pred

    def _predict_pth(self, features: dict[str, Any]) -> float:
        cp = self.pth_checkpoint
        num_cols: list[str] = cp["num_cols"]
        cat_cols: list[str] = cp["cat_cols"]

        # Standardize numerical features
        num_vals = np.array([features[c] for c in num_cols], dtype=np.float32)
        mean = np.array(cp["scaler_mean"], dtype=np.float32)
        scale = np.array(cp["scaler_scale"], dtype=np.float32)
        num_scaled = (num_vals - mean) / scale

        # One-hot encode categorical features (drop="first")
        cat_encoded: list[float] = []
        for idx, col in enumerate(cat_cols):
            categories: list[str] = cp["ohe_categories"][idx]
            drop_idx: int = int(cp["ohe_drop_idx"][idx])
            val = features[col]
            for cat_i, cat_name in enumerate(categories):
                if cat_i == drop_idx:
                    continue
                cat_encoded.append(1.0 if val == cat_name else 0.0)

        x_vec = np.concatenate([num_scaled, np.array(cat_encoded, dtype=np.float32)])
        x_tensor = torch.from_numpy(x_vec).unsqueeze(0)
        with torch.no_grad():
            pred = float(self.torch_model(x_tensor).item())
        return pred

    @staticmethod
    def _interpret_score(score: float) -> tuple[str, str]:
        if score >= 75.0:
            return (
                "Baik",
                "Performa siswa diprediksi baik. Pertahankan pola belajar dan kehadiran.",
            )
        if score >= 65.0:
            return (
                "Perlu Bimbingan",
                "Siswa cukup stabil namun masih berpotensi turun. Guru wali disarankan memantau jam belajar dan tugas.",
            )
        return (
            "Berisiko Tinggi",
            "Siswa berisiko mendapat nilai rendah. Disarankan bimbingan dini, evaluasi kehadiran, dan sesi tutoring.",
        )

    def predict(self, req: StudentFeaturesRequest) -> PredictionResponse:
        raw_features = req.model_dump(exclude={"engine"})
        clipped_features = self._clip_numerical(raw_features)

        if req.engine == "pth":
            raw_pred = self._predict_pth(clipped_features)
        else:
            raw_pred = self._predict_pkl(clipped_features)

        bounded_score = round(float(np.clip(raw_pred, 0.0, 100.0)), 2)
        category, recommendation = self._interpret_score(bounded_score)

        return PredictionResponse(
            predicted_score=bounded_score,
            category=category,  # type: ignore[arg-type]
            recommendation=recommendation,
            engine_used=req.engine,
            model_name=self.metadata.get("model_name", "Ridge Regression (alpha=1)"),
        )

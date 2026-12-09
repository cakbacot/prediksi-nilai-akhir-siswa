"""
Tugas Besar Machine Learning - Part 3 (Model Export: .pkl & .pth)
Mengikuti pipeline preprocessing & pemodelan Ridge Regression dari Part 2
(Student Performance Factors - 19 fitur, target: Exam_Score).

Cara pakai di Google Colab:
1. Upload StudentPerformanceFactors.csv (atau jalankan cell Part 2 sebelumnya)
2. Jalankan skrip ini untuk menghasilkan:
   - models/ridge_model.pkl  (Pipeline scikit-learn)
   - models/ridge_model.pth  (PyTorch Linear model ekuivalen + parameter preprocessing)
   - models/model_metadata.json
3. Di Colab, jalankan files.download("models/ridge_model.pth") dan files.download("models/ridge_model.pkl")
   lalu screenshot proses download untuk laporan Part 3.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RANDOM_STATE = 42

NUMERICAL_FEATURES = [
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity",
]

CATEGORICAL_SCHEMA: dict[str, list[str]] = {
    "Parental_Involvement": ["Low", "Medium", "High"],
    "Access_to_Resources": ["Low", "Medium", "High"],
    "Extracurricular_Activities": ["No", "Yes"],
    "Motivation_Level": ["Low", "Medium", "High"],
    "Internet_Access": ["No", "Yes"],
    "Family_Income": ["Low", "Medium", "High"],
    "Teacher_Quality": ["Low", "Medium", "High"],
    "School_Type": ["Public", "Private"],
    "Peer_Influence": ["Negative", "Neutral", "Positive"],
    "Learning_Disabilities": ["No", "Yes"],
    "Parental_Education_Level": ["High School", "College", "Postgraduate"],
    "Distance_from_Home": ["Near", "Moderate", "Far"],
    "Gender": ["Male", "Female"],
}


class LinearRegressionTorch(nn.Module):
    """PyTorch linear layer matching scikit-learn Ridge Regression weights."""

    def __init__(self, in_features: int) -> None:
        super().__init__()
        self.linear = nn.Linear(in_features, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.linear(x).squeeze(-1)


def generate_fallback_dataset(n_rows: int = 6606, seed: int = RANDOM_STATE) -> pd.DataFrame:
    """
    Generate synthetic data matching the StudentPerformanceFactors schema and
    linear relationships when the original Kaggle CSV is not present locally.
    """
    rng = np.random.default_rng(seed)
    data: dict[str, Any] = {
        "Hours_Studied": rng.integers(1, 45, size=n_rows),
        "Attendance": rng.integers(60, 101, size=n_rows),
        "Sleep_Hours": rng.integers(4, 11, size=n_rows),
        "Previous_Scores": rng.integers(50, 101, size=n_rows),
        "Tutoring_Sessions": rng.integers(0, 9, size=n_rows),
        "Physical_Activity": rng.integers(0, 7, size=n_rows),
    }

    probs: dict[str, list[float]] = {
        "Parental_Involvement": [0.20, 0.50, 0.30],
        "Access_to_Resources": [0.20, 0.50, 0.30],
        "Extracurricular_Activities": [0.40, 0.60],
        "Motivation_Level": [0.30, 0.50, 0.20],
        "Internet_Access": [0.08, 0.92],
        "Family_Income": [0.40, 0.40, 0.20],
        "Teacher_Quality": [0.10, 0.60, 0.30],
        "School_Type": [0.70, 0.30],
        "Peer_Influence": [0.20, 0.40, 0.40],
        "Learning_Disabilities": [0.90, 0.10],
        "Parental_Education_Level": [0.49, 0.30, 0.21],
        "Distance_from_Home": [0.59, 0.30, 0.11],
        "Gender": [0.58, 0.42],
    }

    for col, cats in CATEGORICAL_SCHEMA.items():
        data[col] = rng.choice(cats, size=n_rows, p=probs[col])

    df = pd.DataFrame(data)

    # Realistic linear score formula calibrated to StudentPerformanceFactors (~55-100)
    score = (
        41.5
        + 0.29 * df["Hours_Studied"]
        + 0.20 * df["Attendance"]
        + 0.05 * df["Sleep_Hours"]
        + 0.05 * df["Previous_Scores"]
        + 0.50 * df["Tutoring_Sessions"]
        + 0.19 * df["Physical_Activity"]
        + df["Parental_Involvement"].map({"Low": -1.0, "Medium": 0.0, "High": 1.0})
        + df["Access_to_Resources"].map({"Low": -1.0, "Medium": 0.0, "High": 1.0})
        + df["Motivation_Level"].map({"Low": -0.5, "Medium": 0.0, "High": 0.6})
        + df["Extracurricular_Activities"].map({"No": 0.0, "Yes": 0.5})
        + df["Internet_Access"].map({"No": -0.5, "Yes": 0.5})
        + df["Teacher_Quality"].map({"Low": -0.5, "Medium": 0.0, "High": 0.5})
        + df["Peer_Influence"].map({"Negative": -0.5, "Neutral": 0.0, "Positive": 0.5})
        + df["Learning_Disabilities"].map({"No": 0.0, "Yes": -1.0})
        + df["Parental_Education_Level"].map({"High School": -0.3, "College": 0.2, "Postgraduate": 0.8})
        + df["Distance_from_Home"].map({"Near": 0.4, "Moderate": 0.0, "Far": -0.4})
        + rng.normal(0, 1.5, size=n_rows)
    )
    df["Exam_Score"] = np.clip(np.round(score), 55, 100).astype(int)
    return df


def train_and_export(csv_path: Path | None = None, output_dir: Path = Path("models")) -> dict[str, Any]:
    """Train Ridge Regression pipeline per Part 2 and export both .pkl and .pth."""
    output_dir.mkdir(parents=True, exist_ok=True)

    if csv_path is not None and csv_path.exists():
        df = pd.read_csv(csv_path)
        data_source = f"csv:{csv_path.name}"
    else:
        df = generate_fallback_dataset()
        data_source = "synthetic_calibrated_part2_schema"

    # Cell 2 - Preprocessing sesuai Part 2
    d = df.drop_duplicates()
    d = d.fillna(
        {
            c: d[c].median() if pd.api.types.is_numeric_dtype(d[c]) else d[c].mode()[0]
            for c in d.columns[d.isnull().any()]
        }
    )
    d = d[d["Exam_Score"] <= 100]

    X = d.drop(columns=["Exam_Score"]).copy()
    y = d["Exam_Score"].copy()

    num_cols = NUMERICAL_FEATURES
    cat_cols = list(CATEGORICAL_SCHEMA.keys())

    # IQR Capping sesuai Part 2
    q1 = X[num_cols].quantile(0.25)
    q3 = X[num_cols].quantile(0.75)
    lower_bounds = (q1 - 1.5 * (q3 - q1)).to_dict()
    upper_bounds = (q3 + 1.5 * (q3 - q1)).to_dict()

    for col in num_cols:
        X[col] = X[col].clip(lower_bounds[col], upper_bounds[col])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )

    prep = ColumnTransformer(
        [
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), cat_cols),
        ]
    )

    # Model terbaik Part 2: Ridge(alpha=1)
    pipe = Pipeline([("prep", prep), ("model", Ridge(alpha=1.0))])
    pipe.fit(X_train, y_train)

    y_pred = pipe.predict(X_test)
    mae_test = float(mean_absolute_error(y_test, y_pred))
    rmse_test = float(np.sqrt(mean_squared_error(y_test, y_pred)))
    r2_test = float(r2_score(y_test, y_pred))

    # 1. Export .pkl (scikit-learn pipeline)
    pkl_path = output_dir / "ridge_model.pkl"
    joblib.dump(pipe, pkl_path)

    # 2. Export .pth (PyTorch linear model with exact Ridge weights + scaler/encoder metadata)
    fitted_prep: ColumnTransformer = pipe.named_steps["prep"]
    fitted_ridge: Ridge = pipe.named_steps["model"]
    n_transformed = int(fitted_ridge.coef_.shape[0])

    torch_model = LinearRegressionTorch(n_transformed)
    with torch.no_grad():
        torch_model.linear.weight.copy_(
            torch.tensor(fitted_ridge.coef_, dtype=torch.float32).unsqueeze(0)
        )
        torch_model.linear.bias.copy_(
            torch.tensor([float(fitted_ridge.intercept_)], dtype=torch.float32)
        )

    scaler: StandardScaler = fitted_prep.named_transformers_["num"]
    ohe: OneHotEncoder = fitted_prep.named_transformers_["cat"]

    pth_payload = {
        "model_state_dict": torch_model.state_dict(),
        "in_features": n_transformed,
        "num_cols": num_cols,
        "cat_cols": cat_cols,
        "scaler_mean": scaler.mean_.tolist(),
        "scaler_scale": scaler.scale_.tolist(),
        "ohe_categories": [cats.tolist() for cats in ohe.categories_],
        "ohe_drop_idx": ohe.drop_idx_.tolist(),
        "iqr_lower": {k: float(v) for k, v in lower_bounds.items()},
        "iqr_upper": {k: float(v) for k, v in upper_bounds.items()},
    }
    pth_path = output_dir / "ridge_model.pth"
    torch.save(pth_payload, pth_path)

    # 3. Export metadata JSON
    metadata = {
        "model_name": "Ridge Regression (alpha=1)",
        "data_source": data_source,
        "num_rows": int(len(d)),
        "num_features": len(num_cols) + len(cat_cols),
        "numerical_features": num_cols,
        "categorical_schema": CATEGORICAL_SCHEMA,
        "iqr_bounds": {
            col: {"lower": float(lower_bounds[col]), "upper": float(upper_bounds[col])}
            for col in num_cols
        },
        "metrics_local_run": {
            "mae_test": round(mae_test, 4),
            "rmse_test": round(rmse_test, 4),
            "r2_test": round(r2_test, 4),
        },
        "metrics_part2_colab": {
            "mae_test": 0.4287,
            "rmse_test": 1.5257,
            "r2_test": 0.8240,
            "cv_r2": 0.7161,
            "diagnosis": "Goodfit",
        },
        "artifacts": {
            "pkl": str(pkl_path.as_posix()),
            "pth": str(pth_path.as_posix()),
        },
    }
    meta_path = output_dir / "model_metadata.json"
    meta_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    print(f"Exported .pkl -> {pkl_path}")
    print(f"Exported .pth -> {pth_path}")
    print(f"Exported metadata -> {meta_path}")
    print(f"Local test metrics: MAE={mae_test:.4f}, RMSE={rmse_test:.4f}, R2={r2_test:.4f}")
    return metadata


if __name__ == "__main__":
    csv_candidate = Path("StudentPerformanceFactors.csv")
    train_and_export(csv_path=csv_candidate if csv_candidate.exists() else None)

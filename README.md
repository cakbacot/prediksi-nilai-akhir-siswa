# Student Final Score Prediction System (`Prediksi Nilai Akhir Siswa`)

[![QA & API CI](https://github.com/cakbacot/prediksi-nilai-akhir-siswa/actions/workflows/ci.yml/badge.svg)](https://github.com/cakbacot/prediksi-nilai-akhir-siswa/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-1.0.0-10b981.svg)](CHANGELOG.md)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Vue.js](https://img.shields.io/badge/Vue.js-3.x-4FC08D?logo=vuedotjs&logoColor=white)](https://vuejs.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Sistem pendukung keputusan berbasis web untuk memprediksi nilai akhir siswa (`Exam_Score`, skala 0–100) berdasarkan **19 faktor akademik, kebiasaan belajar, dan latar belakang lingkungan** menggunakan metodologi **CRISP-DM** dan algoritma **Ridge Regression (`alpha=1`)**.

Proyek ini dirancang sebagai portofolio end-to-end yang mencakup artefak **System Analyst**, **Software Implementor**, dan **Quality Assurance (QA)**.

---

## Application Preview

![Prediksi Nilai Akhir Siswa UI Preview](docs/assets/app-preview.png)

---

## Portfolio Role Highlights

| Peran | Fokus & Artefak Utama |
| :--- | :--- |
| **System Analyst** | Perumusan kebutuhan bisnis & sistem melalui [PRD](docs/PRD.md), [SRS](docs/SRS.md) (`FR-01`–`FR-07`, `NFR-01`–`NFR-05`), [Use Case Diagram](docs/USE_CASE.md), [ERD & Data Dictionary](docs/ERD.md), serta [REST API Contract](docs/API_SPEC.md). |
| **Software Implementor** | Integrasi dual-engine model (`ridge_model.pkl` & `ridge_model.pth`) pada FastAPI + Vue.js 3, containerization dengan [Dockerfile](Dockerfile), dan penyusunan [Deployment & User Manual](docs/DEPLOYMENT_GUIDE.md). |
| **Quality Assurance** | Penyusunan [QA Test Plan & Test Cases](docs/QA_TEST_PLAN.md) (`TC-01`–`TC-07`), automated testing (`pytest` + `TestClient`) untuk validasi input, boundary values, dan paritas model `.pkl`/`.pth`, serta pipeline [GitHub Actions CI](.github/workflows/ci.yml). |

---

## System Architecture

```mermaid
flowchart LR
    User(["👤 Guru Wali / User"]) -->|HTTP / Browser| UI["Vue.js 3 + Tailwind UI\n(frontend/index.html)"]
    UI -->|POST /api/predict\nJSON 19 Fitur| API["FastAPI REST API\n(backend/main.py)"]
    API -->|Pydantic Validation| Schema["Schemas\n(backend/schemas.py)"]
    Schema -->|IQR Capping + Scaling + OHE| Engine{"Inference Engine\n(backend/predictor.py)"}
    Engine -->|engine = pkl| PKL["ridge_model.pkl\n(scikit-learn)"]
    Engine -->|engine = pth| PTH["ridge_model.pth\n(PyTorch)"]
```

---

## Model Performance Summary (CRISP-DM Evaluation)

Dataset: *Student Performance Factors* (6.607 baris, 19 fitur, 1 target `Exam_Score`, split 80:20).

| Model | MAE Test | RMSE Test | R² Test | CV R² | Diagnosis |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Linear Regression | 0.4287 | 1.5257 | 0.8240 | 0.7161 | Goodfit |
| **Ridge (`alpha=1`) — Selected** | **0.4287** | **1.5257** | **0.8240** | **0.7161** | **Goodfit** |
| Lasso (`alpha=0.001`) | 0.4292 | 1.5261 | 0.8239 | 0.7162 | Goodfit |
| Random Forest Regressor | 1.0474 | 1.8946 | 0.7286 | 0.6292 | Overfitting |

---

## Quick Start

### 1. Menjalankan Secara Lokal (Python)
```bash
git clone https://github.com/cakbacot/prediksi-nilai-akhir-siswa.git
cd prediksi-nilai-akhir-siswa

pip install -r requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```
- **Web UI:** `http://127.0.0.1:8000/`
- **Swagger API Docs:** `http://127.0.0.1:8000/docs`

### 2. Menjalankan dengan Docker
```bash
docker build -t student-score-predictor:1.0.0 .
docker run -d -p 8000:8000 --name score-predictor student-score-predictor:1.0.0
```

### 3. Menjalankan Automated QA Tests
```bash
python -m pytest -v
```
Cakupan pengujian (`7/7 passed`): akses UI (`/`), health check, metadata 19 fitur, paritas prediksi `.pkl` vs `.pth`, klasifikasi 3 kategori risiko, boundary values, dan error handling (`422`).

---

## Dokumentasi Lengkap (`docs/`)

- [Product Requirements Document (PRD)](docs/PRD.md)
- [System Requirements Specification (SRS)](docs/SRS.md)
- [Use Case Diagram & Specifications](docs/USE_CASE.md)
- [Entity Relationship Diagram (ERD) & Data Dictionary](docs/ERD.md)
- [REST API Specification](docs/API_SPEC.md)
- [Deployment & Implementation Guide](docs/DEPLOYMENT_GUIDE.md)
- [QA Test Plan & Test Cases](docs/QA_TEST_PLAN.md)
- [Changelog](CHANGELOG.md) · [License (MIT)](LICENSE)

# Prediksi Nilai Akhir Siswa (Student Performance Prediction System)

> **✅ Status: Finalized (`v1.0.0` — Production Ready)**
>
> Proyek aplikasi web end-to-end untuk memprediksi nilai akhir siswa berbasis Machine Learning, dirancang dan didokumentasikan secara menyeluruh sebagai portofolio **System Analyst**, **Software Implementor**, dan **Quality Assurance (QA)**.

---

## Ringkasan Proyek

Aplikasi ini membantu **guru wali / pembimbing akademik** mendeteksi dini siswa yang berisiko memperoleh nilai akhir rendah (`Exam_Score`, rentang 0–100) berdasarkan **19 faktor siswa** dari dataset *Student Performance Factors* (6.607 baris) menggunakan metodologi **CRISP-DM** dan algoritma **Ridge Regression (`alpha=1`)**.

### Tech Stack
- **Machine Learning:** Python, `scikit-learn` (`ridge_model.pkl`), `PyTorch` (`ridge_model.pth`), `pandas`, `numpy`
- **Backend REST API:** FastAPI, Pydantic, Uvicorn
- **Frontend Web UI:** Vue.js 3 + Tailwind CSS
- **Deployment (Software Implementor):** Docker (`Dockerfile`), Uvicorn ASGI
- **Quality Assurance (QA):** `pytest`, `FastAPI TestClient` (`httpx`), Boundary & Parity Testing

---

## Struktur Repositori

```text
├── backend/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app & static frontend serving
│   ├── predictor.py             # Dual-engine inference (.pkl & .pth) + IQR capping
│   └── schemas.py               # Pydantic request/response validation
├── frontend/
│   └── index.html               # Vue.js 3 Single Page Application
├── models/
│   ├── ridge_model.pkl          # Scikit-learn Ridge Regression pipeline
│   ├── ridge_model.pth          # PyTorch linear model + preprocessing metadata
│   └── model_metadata.json      # Skema 19 fitur, IQR bounds, dan metrik evaluasi
├── notebooks/
│   └── export_model_part3.py    # Skrip training & ekspor model .pkl/.pth
├── docs/
│   ├── PRD.md                   # [System Analyst] Product Requirements Document
│   ├── SRS.md                   # [System Analyst] System Requirements Specification
│   ├── USE_CASE.md              # [System Analyst] Use Case Diagram & Specifications
│   ├── ERD.md                   # [System Analyst] Entity Relationship Diagram & Data Dictionary
│   ├── API_SPEC.md              # [System Analyst] REST API Contract
│   ├── DEPLOYMENT_GUIDE.md      # [Software Implementor] Setup, Docker & User Manual
│   └── QA_TEST_PLAN.md          # [Quality Assurance] Test Plan & Test Cases (TC-01 s/d TC-07)
├── tests/
│   └── test_api.py              # Automated QA test suite (7 test cases)
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Cara Menjalankan (Lokal & Docker)

### Opsi 1: Lokal (Python)
```bash
pip install -r requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```
Buka `http://127.0.0.1:8000/` (Web UI) atau `http://127.0.0.1:8000/docs` (Swagger API).

### Opsi 2: Docker
```bash
docker build -t student-score-predictor:1.0.0 .
docker run -d -p 8000:8000 student-score-predictor:1.0.0
```

### Menjalankan Automated QA Tests
```bash
python -m pytest -v
```

---

## Portofolio Dokumentasi (`docs/`)

| Peran | Dokumen | Deskripsi | Link |
| :--- | :--- | :--- | :--- |
| **System Analyst** | **PRD** | Latar belakang bisnis, tujuan produk, scope, dan metrik sukses | [docs/PRD.md](docs/PRD.md) |
| **System Analyst** | **SRS** | Kebutuhan fungsional (`FR-01`–`FR-07`) & non-fungsional (`NFR-01`–`NFR-05`) | [docs/SRS.md](docs/SRS.md) |
| **System Analyst** | **Use Case** | Diagram Use Case (Mermaid) & alur interaksi aktor | [docs/USE_CASE.md](docs/USE_CASE.md) |
| **System Analyst** | **ERD** | Entity Relationship Diagram & kamus data 19 fitur | [docs/ERD.md](docs/ERD.md) |
| **System Analyst** | **API Spec** | Kontrak endpoint `GET /api/health`, `GET /api/metadata`, `POST /api/predict` | [docs/API_SPEC.md](docs/API_SPEC.md) |
| **Software Implementor** | **Deployment Guide** | Panduan instalasi, konfigurasi Docker, & User Manual guru wali | [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) |
| **Quality Assurance** | **QA Test Plan** | Rencana uji & 7 Test Case (Positive, Negative, Boundary, Parity) | [docs/QA_TEST_PLAN.md](docs/QA_TEST_PLAN.md) |

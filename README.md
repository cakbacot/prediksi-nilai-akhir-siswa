# Prediksi Nilai Akhir Siswa (Student Performance Prediction)

> **🚧 Status: Under Maintenance / In Development (Part 3)**
>
> Proyek ini saat ini berada pada **Tahap Pengembangan (Part 3)** dan **belum final** (menunggu tahap finalisasi di **Part 4**). Dokumentasi sistem (PRD, SRS, Use Case, ERD, API Spec) serta implementasi aplikasi terus disempurnakan sebagai bagian dari portofolio **System Analyst, Software Implementor, dan Quality Assurance**.

---

## Ringkasan Proyek

Aplikasi berbasis web untuk memprediksi nilai akhir siswa (`Exam_Score`, rentang 0–100) menggunakan pendekatan **CRISP-DM** dan algoritma **Ridge Regression (`alpha=1`)** yang dilatih pada dataset *Student Performance Factors* (6.607 baris, 19 fitur input).

Tujuan utama sistem ini adalah membantu **guru wali / pihak akademik** mendeteksi dini siswa yang berisiko memperoleh nilai rendah agar bimbingan dapat diberikan tepat waktu.

### Tech Stack
- **Machine Learning:** Python, `scikit-learn` (`ridge_model.pkl`), `PyTorch` (`ridge_model.pth`), `pandas`, `numpy`
- **Backend REST API:** FastAPI, Pydantic, Uvicorn
- **Frontend Web UI:** Vue.js 3 + Tailwind CSS
- **Testing (QA):** `pytest`, `httpx` (`FastAPI TestClient`)

---

## Struktur Repositori

```text
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI app & static frontend serving
│   ├── predictor.py         # Inference engine (.pkl & .pth) + IQR capping
│   └── schemas.py           # Pydantic request/response validation
├── frontend/
│   └── index.html           # Vue.js 3 Single Page Application
├── models/
│   ├── ridge_model.pkl      # Scikit-learn Ridge Regression pipeline
│   ├── ridge_model.pth      # PyTorch linear model + preprocessing metadata
│   └── model_metadata.json  # Skema fitur, IQR bounds, dan metrik evaluasi
├── notebooks/
│   └── export_model_part3.py # Skrip training & ekspor model .pkl/.pth
├── docs/
│   ├── PRD.md               # Product Requirements Document
│   ├── SRS.md               # System Requirements Specification
│   ├── USE_CASE.md          # Use Case Diagram & Spesifikasi
│   ├── ERD.md               # Entity Relationship Diagram & Data Dictionary
│   └── API_SPEC.md          # Kontrak REST API
├── tests/
│   └── test_api.py          # Automated API & model parity tests
├── requirements.txt
└── README.md
```

---

## Cara Menjalankan Secara Lokal

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Jalankan server FastAPI + Vue.js UI:**
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
3. **Buka aplikasi di browser:**
   - Web UI: `http://127.0.0.1:8000/`
   - Swagger API Docs: `http://127.0.0.1:8000/docs`
4. **Jalankan automated tests:**
   ```bash
   pytest -v
   ```

---

## Dokumentasi Analisis & Desain Sistem (`docs/`)

| Dokumen | Deskripsi | Link |
| :--- | :--- | :--- |
| **PRD** | Product Requirements Document (latar belakang, tujuan, ruang lingkup, metrik) | [docs/PRD.md](docs/PRD.md) |
| **SRS** | System Requirements Specification (kebutuhan fungsional & non-fungsional) | [docs/SRS.md](docs/SRS.md) |
| **Use Case** | Diagram Use Case & spesifikasi skenario interaksi pengguna | [docs/USE_CASE.md](docs/USE_CASE.md) |
| **ERD** | Entity Relationship Diagram & kamus data sistem | [docs/ERD.md](docs/ERD.md) |
| **API Spec** | Dokumentasi endpoint REST API (`POST /api/predict`, `GET /api/health`, `GET /api/metadata`) | [docs/API_SPEC.md](docs/API_SPEC.md) |

---

## Roadmap

- [x] **Part 1:** Perumusan ide ML (CRISP-DM), kebutuhan bisnis, dan desain arsitektur
- [x] **Part 2:** Preprocessing, tuning (Linear, Ridge, Lasso, Random Forest), dan evaluasi model terbaik (`Ridge`)
- [x] **Part 3 (Current — Under Maintenance):** Ekspor model `.pkl` & `.pth`, implementasi FastAPI + Vue.js UI, serta penyusunan dokumentasi awal (PRD, SRS, Use Case, ERD, API)
- [ ] **Part 4 (Upcoming):** Finalisasi sistem, pengujian QA menyeluruh (Test Plan & UAT), dan deployment produksi

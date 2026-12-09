# Quality Assurance (QA) Test Plan & Test Cases
## Prediksi Nilai Akhir Siswa (`v1.0.0`)

> **Status Dokumen:** Finalized (v1.0.0)  
> **Peran Terkait:** Quality Assurance (QA)

---

## 1. Tujuan & Ruang Lingkup Pengujian
Memastikan seluruh endpoint REST API, validasi skema input Pydantic, konsistensi inferensi antara model `ridge_model.pkl` (`scikit-learn`) dan `ridge_model.pth` (`PyTorch`), serta penyajian antarmuka Vue.js 3 berjalan sesuai spesifikasi SRS dan API Spec.

## 2. Lingkungan Pengujian
- **Framework:** `pytest` + `FastAPI TestClient` (`httpx`)
- **Perintah Eksekusi:** `python -m pytest -v`

---

## 3. Daftar Test Case

| ID | Skenario Uji | Tipe | Input / Langkah | Ekspektasi Hasil | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Akses Halaman Utama UI | Positive | `GET /` | HTTP `200`, HTML memuat judul `Prediksi Nilai Akhir Siswa` | Passed |
| **TC-02** | Health Check API | Positive | `GET /api/health` | HTTP `200`, `status == "ok"`, model `Ridge Regression` aktif | Passed |
| **TC-03** | Metadata Model & Skema | Positive | `GET /api/metadata` | HTTP `200`, `num_features == 19`, artefak `.pkl` & `.pth` tersedia | Passed |
| **TC-04** | Paritas Inferensi `.pkl` vs `.pth` | Positive | `POST /api/predict` payload sama dengan `engine="pkl"` dan `engine="pth"` | HTTP `200`, selisih `predicted_score` `< 0.05` | Passed |
| **TC-05** | Klasifikasi 3 Kategori Risiko | Positive | `POST /api/predict` profil *Berprestasi*, *Rata-rata*, *Berisiko* | Kategori sesuai rentang: *Baik* (`>=75`), *Perlu Bimbingan* (`65–74.99`), *Berisiko Tinggi* (`<65`) | Passed |
| **TC-06** | Boundary Value Input | Boundary | `Hours_Studied=0`, `Attendance=100`, `Previous_Scores=0` | HTTP `200`, skor tetap ter-clamp di rentang `0.0 – 100.0` | Passed |
| **TC-07** | Validasi Input di Luar Batas | Negative | `POST /api/predict` dengan `Attendance=150` | HTTP `422 Unprocessable Entity` | Passed |

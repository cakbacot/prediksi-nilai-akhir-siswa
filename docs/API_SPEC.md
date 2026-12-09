# REST API Specification
## Prediksi Nilai Akhir Siswa

> **Status Dokumen:** Draft / Under Maintenance (Part 3 — Menunggu Finalisasi Part 4)  
> **Base URL (Lokal):** `http://127.0.0.1:8000`  
> **Interactive Docs (Swagger):** `http://127.0.0.1:8000/docs`

---

## 1. `GET /api/health`
Memeriksa status layanan API dan model yang aktif.

**Response `200 OK`:**
```json
{
  "status": "ok",
  "phase": "Part 3 (Under Maintenance)",
  "model": "Ridge Regression (alpha=1)"
}
```

---

## 2. `GET /api/metadata`
Mengembalikan metadata model, daftar fitur, batas IQR capping, serta metrik evaluasi Part 2.

---

## 3. `POST /api/predict`
Melakukan prediksi nilai akhir siswa berdasarkan 19 fitur input.

**Request Body (`application/json`):**
```json
{
  "Hours_Studied": 20,
  "Attendance": 85,
  "Parental_Involvement": "Medium",
  "Access_to_Resources": "Medium",
  "Extracurricular_Activities": "Yes",
  "Sleep_Hours": 7,
  "Previous_Scores": 78,
  "Motivation_Level": "Medium",
  "Internet_Access": "Yes",
  "Tutoring_Sessions": 1,
  "Family_Income": "Medium",
  "Teacher_Quality": "Medium",
  "School_Type": "Public",
  "Peer_Influence": "Positive",
  "Physical_Activity": 3,
  "Learning_Disabilities": "No",
  "Parental_Education_Level": "College",
  "Distance_from_Home": "Near",
  "Gender": "Male",
  "engine": "pkl"
}
```
- Nilai `engine` dapat berupa `"pkl"` (default, scikit-learn) atau `"pth"` (PyTorch).

**Response `200 OK`:**
```json
{
  "predicted_score": 69.51,
  "category": "Perlu Bimbingan",
  "recommendation": "Siswa cukup stabil namun masih berpotensi turun. Guru wali disarankan memantau jam belajar dan tugas.",
  "engine_used": "pkl",
  "model_name": "Ridge Regression (alpha=1)"
}
```

**Response `422 Unprocessable Entity`:**
Dikembalikan otomatis oleh FastAPI apabila terdapat tipe data salah, field kosong, atau nilai di luar batas validasi.

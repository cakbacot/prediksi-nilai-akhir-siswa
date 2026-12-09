# System Requirements Specification (SRS)
## Prediksi Nilai Akhir Siswa

> **Status Dokumen:** Draft / Under Maintenance (Part 3 — Menunggu Finalisasi Part 4)  
> **Versi:** 0.3.0

---

## 1. Pendahuluan
Dokumen ini merinci kebutuhan fungsional dan non-fungsional untuk sistem **Prediksi Nilai Akhir Siswa** yang mengintegrasikan model Machine Learning Ridge Regression ke dalam aplikasi web berbasis **FastAPI** dan **Vue.js**.

## 2. Arsitektur Umum Sistem
```text
[Browser / Vue.js 3 UI]  <-- HTTP/JSON -->  [FastAPI REST API]  -->  [Predictor (.pkl / .pth)]
```

## 3. Kebutuhan Fungsional (Functional Requirements)

| ID | Kebutuhan | Deskripsi |
| :--- | :--- | :--- |
| **FR-01** | Input Data Siswa | Sistem menyediakan form untuk mengisi 6 fitur numerik dan 13 fitur kategorikal sesuai dataset *Student Performance Factors*. |
| **FR-02** | Validasi Input | Backend memvalidasi tipe data, rentang angka (misal `Attendance` 0–100, `Hours_Studied` 0–60), dan nilai enum kategorikal menggunakan Pydantic. |
| **FR-03** | Preprocessing Otomatis | Sistem menerapkan *IQR capping* pada fitur numerik serta *StandardScaler* dan *OneHotEncoder* secara konsisten sebelum inferensi. |
| **FR-04** | Pemilihan Engine Model | Pengguna dapat memilih engine inferensi `.pkl` (scikit-learn) atau `.pth` (PyTorch). |
| **FR-05** | Prediksi & Interpretasi | Sistem mengembalikan `predicted_score` (0–100), `category` (*Baik*, *Perlu Bimbingan*, *Berisiko Tinggi*), dan `recommendation`. |
| **FR-06** | Simulasi Preset | UI menyediakan tombol preset (*Berprestasi*, *Rata-rata*, *Berisiko*) untuk mengisi form secara otomatis. |
| **FR-07** | Health & Metadata API | Sistem menyediakan endpoint `/api/health` dan `/api/metadata` untuk memantau kesiapan model. |

## 4. Kebutuhan Non-Fungsional (Non-Functional Requirements)

| ID | Kategori | Spesifikasi |
| :--- | :--- | :--- |
| **NFR-01** | **Portabilitas** | Aplikasi dapat dijalankan secara lokal dengan Python 3.12+ tanpa memerlukan build step Node.js yang kompleks. |
| **NFR-02** | **Keandalan Model** | Output prediksi engine `.pkl` dan `.pth` harus konsisten dengan toleransi perbedaan `< 0.05`. |
| **NFR-03** | **Usability** | Antarmuka web responsif (desktop & mobile) dengan label berbahasa Indonesia yang jelas untuk guru wali. |
| **NFR-04** | **Maintainability** | Kode backend terpisah jelas antara routing (`main.py`), skema validasi (`schemas.py`), dan logika inferensi (`predictor.py`). |
| **NFR-05** | **Testability** | Tersedia automated test menggunakan `pytest` untuk memverifikasi seluruh endpoint dan validasi input. |

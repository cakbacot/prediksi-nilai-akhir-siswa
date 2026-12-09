# Use Case Specification
## Prediksi Nilai Akhir Siswa

> **Status Dokumen:** Draft / Under Maintenance (Part 3 — Menunggu Finalisasi Part 4)

---

## 1. Use Case Diagram

```mermaid
flowchart LR
    Guru(["👤 Guru Wali"])
    Admin(["🛠️ Developer / QA"])

    subgraph Sistem["Sistem Prediksi Nilai Akhir Siswa (Part 3)"]
        UC1["UC-01: Mengisi Data Faktor Siswa"]
        UC2["UC-02: Memilih Preset Profil Siswa"]
        UC3["UC-03: Memilih Engine Model (.pkl / .pth)"]
        UC4["UC-04: Melihat Hasil Prediksi & Rekomendasi"]
        UC5["UC-05: Cek Status & Metadata API"]
    end

    Guru --> UC1
    Guru --> UC2
    Guru --> UC3
    Guru --> UC4
    Admin --> UC5
```

---

## 2. Spesifikasi Use Case Utama

### UC-01 & UC-04: Prediksi Nilai Akhir Siswa
- **Aktor:** Guru Wali
- **Precondition:** Server FastAPI aktif dan model `.pkl` serta `.pth` berhasil dimuat.
- **Alur Utama (Main Flow):**
  1. Guru wali membuka halaman utama aplikasi web Vue.js (`/`).
  2. Guru wali mengisi 19 fitur siswa (jam belajar, kehadiran, skor sebelumnya, dll.) atau memilih salah satu preset (UC-02).
  3. Guru wali memilih engine model (`pkl` atau `pth`) (UC-03).
  4. Guru wali menekan tombol **Prediksi Nilai Akhir**.
  5. Frontend mengirim request `POST /api/predict` dalam format JSON.
  6. Backend memvalidasi input, menerapkan *IQR capping*, menjalankan inferensi model, dan mengembalikan skor prediksi beserta kategori risiko dan rekomendasi.
  7. Frontend menampilkan angka prediksi, badge kategori, dan teks rekomendasi.
- **Alur Alternatif (Alternate Flow — Input Tidak Valid):**
  - Jika nilai di luar batas (misal `Attendance > 100`), backend mengembalikan HTTP `422 Unprocessable Entity` dan frontend menampilkan pesan error.

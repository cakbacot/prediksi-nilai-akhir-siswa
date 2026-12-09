# Deployment & Implementation Guide
## Prediksi Nilai Akhir Siswa (`v1.0.0`)

> **Status Dokumen:** Finalized (v1.0.0)  
> **Peran Terkait:** Software Implementor

---

## 1. Prasyarat Sistem
- **Python:** 3.10 – 3.12
- **pip:** Terbaru (`python -m pip install --upgrade pip`)
- **Docker (Opsional):** Untuk deployment berbasis container
- **Koneksi Internet (Browser):** Diperlukan pada sisi klien untuk memuat CDN Vue.js 3 dan Tailwind CSS

---

## 2. Instalasi & Menjalankan Secara Lokal

```bash
# 1. Clone repositori
git clone https://github.com/cakbacot/prediksi-nilai-akhir-siswa.git
cd prediksi-nilai-akhir-siswa

# 2. (Opsional) Buat virtual environment
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Jalankan server FastAPI + Vue.js UI
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Akses melalui browser:
- **Aplikasi Web (UI):** `http://127.0.0.1:8000/`
- **Swagger API Docs:** `http://127.0.0.1:8000/docs`

---

## 3. Deployment Menggunakan Docker

```bash
# Build image
docker build -t student-score-predictor:1.0.0 .

# Jalankan container
docker run -d -p 8000:8000 --name score-predictor student-score-predictor:1.0.0
```

Verifikasi kesehatan layanan setelah container berjalan:
```bash
curl http://127.0.0.1:8000/api/health
```

---

## 4. Panduan Pengguna Singkat (User Manual — Guru Wali)
1. Buka halaman utama aplikasi pada browser.
2. Pilih **Model Engine** (`ridge_model.pkl` untuk scikit-learn atau `ridge_model.pth` untuk PyTorch).
3. Isi 19 faktor profil siswa pada form, atau klik salah satu tombol **Preset** (*Berprestasi*, *Rata-rata*, *Berisiko*) untuk simulasi cepat.
4. Klik **Prediksi Nilai Akhir**.
5. Tinjau **Skor Prediksi (0–100)**, **Kategori Risiko** (*Baik*, *Perlu Bimbingan*, *Berisiko Tinggi*), dan **Rekomendasi** yang muncul pada panel kanan.

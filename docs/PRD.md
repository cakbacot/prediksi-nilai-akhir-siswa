# Product Requirements Document (PRD)
## Prediksi Nilai Akhir Siswa

> **Status Dokumen:** Draft / Under Maintenance (Part 3 — Menunggu Finalisasi Part 4)  
> **Versi:** 0.3.0

---

## 1. Latar Belakang & Masalah
Di lingkungan sekolah maupun perguruan tinggi, siswa yang berisiko mendapatkan nilai akhir rendah sering kali baru teridentifikasi setelah ujian akhir berlangsung. Akibatnya, guru wali atau pembimbing akademik terlambat memberikan intervensi atau bimbingan tambahan yang tepat sasaran.

## 2. Tujuan Produk
Menyediakan aplikasi web interaktif berbasis Machine Learning untuk memprediksi nilai akhir siswa (`Exam_Score`, skala 0–100) berdasarkan 19 faktor akademik, kebiasaan belajar, dan latar belakang lingkungan siswa, sehingga guru wali dapat mengambil tindakan preventif lebih awal.

## 3. Target Pengguna
- **Guru Wali / Pembimbing Akademik:** Menginput data profil belajar siswa untuk melihat estimasi nilai akhir, kategori risiko, dan rekomendasi tindakan.
- **Administrator / Tim Teknis (Part 4):** Memantau status model, API, dan kelayakan integrasi sistem.

## 4. Ruang Lingkup Fitur (Scope)
### Termasuk dalam Part 3 (In-Scope — WIP)
1. Form input 19 fitur siswa berbasis web (Vue.js 3).
2. Preset profil siswa (*Berprestasi*, *Rata-rata*, *Berisiko*) untuk simulasi cepat.
3. Pemilihan engine inferensi model: `ridge_model.pkl` (scikit-learn) dan `ridge_model.pth` (PyTorch).
4. REST API (`FastAPI`) untuk melakukan prediksi real-time (`POST /api/predict`).
5. Klasifikasi hasil prediksi ke dalam 3 kategori: **Baik** (`>= 75`), **Perlu Bimbingan** (`65 - 74.99`), dan **Berisiko Tinggi** (`< 65`).

### Rencana Pengembangan (Part 4 — Out of Scope saat ini)
- Penyimpanan riwayat prediksi ke database relasional.
- Autentikasi pengguna (login guru wali).
- Upload batch CSV untuk memprediksi satu kelas sekaligus.
- Deployment cloud produksi & pengujian UAT penuh.

## 5. Metrik Keberhasilan
- **Kualitas Model (Part 2):** `MAE Test <= 0.50` (tercapai `0.4287` pada Colab), `R² Test >= 0.80` (tercapai `0.8240`), diagnosis `Goodfit`.
- **Konsistensi Engine:** Prediksi antara `.pkl` dan `.pth` harus identik (selisih `< 0.05` poin).
- **Waktu Respons API:** `< 500 ms` per request prediksi tunggal.

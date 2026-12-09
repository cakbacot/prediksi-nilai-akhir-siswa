# Entity Relationship Diagram (ERD) & Data Dictionary
## Prediksi Nilai Akhir Siswa

> **Status Dokumen:** Draft / Under Maintenance (Part 3 — Menunggu Finalisasi Part 4)  
> *Catatan: Pada Part 3, sistem berjalan secara stateless (inferensi real-time tanpa database persisten). ERD di bawah mendokumentasikan skema entitas dataset utama serta rancangan tabel log prediksi yang direncanakan untuk finalisasi di Part 4.*

---

## 1. Entity Relationship Diagram

```mermaid
erDiagram
    STUDENT_PROFILE {
        int id PK
        int hours_studied
        int attendance
        int sleep_hours
        int previous_scores
        int tutoring_sessions
        int physical_activity
        string parental_involvement
        string access_to_resources
        string extracurricular_activities
        string motivation_level
        string internet_access
        string family_income
        string teacher_quality
        string school_type
        string peer_influence
        string learning_disabilities
        string parental_education_level
        string distance_from_home
        string gender
    }

    MODEL_ARTIFACT {
        string model_id PK
        string model_name
        string format "pkl | pth"
        float mae_test
        float rmse_test
        float r2_test
    }

    PREDICTION_LOG {
        int log_id PK
        int student_id FK
        string model_id FK
        float predicted_score
        string category
        string recommendation
        datetime created_at
    }

    STUDENT_PROFILE ||--o{ PREDICTION_LOG : "memiliki"
    MODEL_ARTIFACT ||--o{ PREDICTION_LOG : "menghasilkan"
```

---

## 2. Kamus Data Input (19 Fitur Dataset)

| Kolom | Tipe | Rentang / Nilai Valid |
| :--- | :--- | :--- |
| `Hours_Studied` | Integer | 0 – 60 (jam/minggu) |
| `Attendance` | Integer | 0 – 100 (%) |
| `Sleep_Hours` | Integer | 0 – 24 (jam/hari) |
| `Previous_Scores` | Integer | 0 – 100 |
| `Tutoring_Sessions` | Integer | 0 – 20 |
| `Physical_Activity` | Integer | 0 – 20 (jam/minggu) |
| `Parental_Involvement` | Enum | `Low`, `Medium`, `High` |
| `Access_to_Resources` | Enum | `Low`, `Medium`, `High` |
| `Extracurricular_Activities` | Enum | `No`, `Yes` |
| `Motivation_Level` | Enum | `Low`, `Medium`, `High` |
| `Internet_Access` | Enum | `No`, `Yes` |
| `Family_Income` | Enum | `Low`, `Medium`, `High` |
| `Teacher_Quality` | Enum | `Low`, `Medium`, `High` |
| `School_Type` | Enum | `Public`, `Private` |
| `Peer_Influence` | Enum | `Negative`, `Neutral`, `Positive` |
| `Learning_Disabilities` | Enum | `No`, `Yes` |
| `Parental_Education_Level` | Enum | `High School`, `College`, `Postgraduate` |
| `Distance_from_Home` | Enum | `Near`, `Moderate`, `Far` |
| `Gender` | Enum | `Male`, `Female` |

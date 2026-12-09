"""Automated QA test suite for Prediksi Nilai Akhir Siswa (v1.0.0)."""

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

SAMPLE_STUDENT = {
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
}


def test_ui_homepage() -> None:
    """TC-01: Halaman utama Vue.js harus tersedia dengan HTTP 200."""
    res = client.get("/")
    assert res.status_code == 200
    assert "Prediksi Nilai Akhir Siswa" in res.text


def test_health_endpoint() -> None:
    """TC-02: Health check endpoint mengembalikan status ok dan versi aktif."""
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert "Ridge" in body["model"]


def test_metadata_endpoint() -> None:
    """TC-03: Metadata endpoint mengembalikan 19 fitur dan artefak .pkl/.pth."""
    res = client.get("/api/metadata")
    assert res.status_code == 200
    body = res.json()
    assert body["num_features"] == 19
    assert "pkl" in body["artifacts"]
    assert "pth" in body["artifacts"]


def test_predict_pkl_and_pth_parity() -> None:
    """TC-04: Engine .pkl dan .pth menghasilkan prediksi yang konsisten."""
    res_pkl = client.post("/api/predict", json={**SAMPLE_STUDENT, "engine": "pkl"})
    res_pth = client.post("/api/predict", json={**SAMPLE_STUDENT, "engine": "pth"})

    assert res_pkl.status_code == 200
    assert res_pth.status_code == 200

    pkl_body = res_pkl.json()
    pth_body = res_pth.json()

    assert pkl_body["engine_used"] == "pkl"
    assert pth_body["engine_used"] == "pth"
    assert 0.0 <= pkl_body["predicted_score"] <= 100.0
    assert abs(pkl_body["predicted_score"] - pth_body["predicted_score"]) < 0.05


def test_predict_risk_categories() -> None:
    """TC-05: Profil Berprestasi dan Berisiko menghasilkan kategori yang sesuai."""
    high_profile = {
        **SAMPLE_STUDENT,
        "Hours_Studied": 35,
        "Attendance": 98,
        "Previous_Scores": 95,
        "Parental_Involvement": "High",
        "Access_to_Resources": "High",
        "Motivation_Level": "High",
        "Tutoring_Sessions": 3,
    }
    risk_profile = {
        **SAMPLE_STUDENT,
        "Hours_Studied": 5,
        "Attendance": 60,
        "Previous_Scores": 50,
        "Parental_Involvement": "Low",
        "Access_to_Resources": "Low",
        "Motivation_Level": "Low",
        "Tutoring_Sessions": 0,
        "Learning_Disabilities": "Yes",
    }

    res_high = client.post("/api/predict", json=high_profile)
    res_risk = client.post("/api/predict", json=risk_profile)

    assert res_high.status_code == 200
    assert res_risk.status_code == 200
    assert res_high.json()["category"] == "Baik"
    assert res_risk.json()["category"] in {"Perlu Bimbingan", "Berisiko Tinggi"}
    assert res_high.json()["predicted_score"] > res_risk.json()["predicted_score"]


def test_predict_boundary_values() -> None:
    """TC-06: Nilai batas minimum/maksimum tetap menghasilkan skor valid 0-100."""
    boundary_payload = {
        **SAMPLE_STUDENT,
        "Hours_Studied": 0,
        "Attendance": 100,
        "Previous_Scores": 0,
    }
    res = client.post("/api/predict", json=boundary_payload)
    assert res.status_code == 200
    assert 0.0 <= res.json()["predicted_score"] <= 100.0


def test_predict_validation_error() -> None:
    """TC-07: Input di luar rentang validasi mengembalikan HTTP 422."""
    invalid = {**SAMPLE_STUDENT, "Attendance": 150}
    res = client.post("/api/predict", json=invalid)
    assert res.status_code == 422

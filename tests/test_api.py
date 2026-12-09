"""Automated API tests for Prediksi Nilai Akhir Siswa (Part 3)."""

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


def test_health_endpoint() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert "Ridge" in body["model"]


def test_metadata_endpoint() -> None:
    res = client.get("/api/metadata")
    assert res.status_code == 200
    body = res.json()
    assert body["num_features"] == 19
    assert "pkl" in body["artifacts"]
    assert "pth" in body["artifacts"]


def test_predict_pkl_and_pth_parity() -> None:
    res_pkl = client.post("/api/predict", json={**SAMPLE_STUDENT, "engine": "pkl"})
    res_pth = client.post("/api/predict", json={**SAMPLE_STUDENT, "engine": "pth"})

    assert res_pkl.status_code == 200
    assert res_pth.status_code == 200

    pkl_body = res_pkl.json()
    pth_body = res_pth.json()

    assert pkl_body["engine_used"] == "pkl"
    assert pth_body["engine_used"] == "pth"
    assert 0.0 <= pkl_body["predicted_score"] <= 100.0
    # .pkl and .pth must produce identical predictions within floating point tolerance
    assert abs(pkl_body["predicted_score"] - pth_body["predicted_score"]) < 0.05


def test_predict_validation_error() -> None:
    invalid = {**SAMPLE_STUDENT, "Attendance": 150}
    res = client.post("/api/predict", json=invalid)
    assert res.status_code == 422

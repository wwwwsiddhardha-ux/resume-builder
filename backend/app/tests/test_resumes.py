from fastapi.testclient import TestClient
from app.main import app
from app.models.resume import Resume
from app.schemas.resume import ResumeCreate, ResumeUpdate

client = TestClient(app)

def test_create_resume():
    resume_data = {
        "title": "Software Engineer",
        "experience": "5 years of experience in software development.",
        "education": "Bachelor's in Computer Science",
        "skills": ["Python", "JavaScript", "SQL"]
    }
    response = client.post("/api/v1/resumes/", json=resume_data)
    assert response.status_code == 201
    assert response.json()["title"] == resume_data["title"]

def test_get_resume():
    response = client.get("/api/v1/resumes/1")
    assert response.status_code == 200
    assert "title" in response.json()

def test_update_resume():
    update_data = {
        "title": "Senior Software Engineer",
        "experience": "6 years of experience in software development.",
        "education": "Bachelor's in Computer Science",
        "skills": ["Python", "JavaScript", "SQL", "Django"]
    }
    response = client.put("/api/v1/resumes/1", json=update_data)
    assert response.status_code == 200
    assert response.json()["title"] == update_data["title"]

def test_delete_resume():
    response = client.delete("/api/v1/resumes/1")
    assert response.status_code == 204
    response = client.get("/api/v1/resumes/1")
    assert response.status_code == 404
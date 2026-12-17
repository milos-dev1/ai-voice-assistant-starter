from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)

def test_health():
    assert client.get("/health").json()=={"status":"ok"}

def test_home():
    response=client.get("/")
    assert response.status_code==200
    assert "AI Voice Assistant" in response.text

def test_blank_message_rejected():
    response=client.post("/api/chat",json={"message":"   "})
    assert response.status_code==400

def test_empty_message_validation():
    response=client.post("/api/chat",json={"message":""})
    assert response.status_code==422

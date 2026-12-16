from fastapi.testclient import TestClient
from main import app, VERSION

client = TestClient(app)

def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["nom"] == "Mauvais Nom"
    assert r.json()["version"] == VERSION

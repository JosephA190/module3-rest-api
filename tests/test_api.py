import pytest
import sqlite3
import tempfile
import os
from fastapi.testclient import TestClient
from app.main import create_app

@pytest.fixture
def db_path():
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        path = f.name
    yield path
    try:
        os.unlink(path)
    except OSError:
        pass

@pytest.fixture
def client(db_path):
    with TestClient(create_app(db_path=db_path)) as test_client:
        yield test_client

def test_greeting_returns_json(client):
    response = client.get("/api/hello")
    assert response.status_code == 200
    assert isinstance(response.json()["message"], str)

def test_valid_post_returns_created_idea(client):
    response = client.post("/api/ideas", json={"title": "Start a coding club", "category": "clubs"})
    assert response.status_code == 201
    assert response.json()["id"] is not None
    assert response.json()["title"] == "Start a coding club"
    assert response.json()["category"] == "clubs"

def test_spaces_only_title_returns_400(client):
    count_before = len(client.get("/api/ideas").json())
    response = client.post("/api/ideas", json={"title": "   ", "category": "clubs"})
    assert response.status_code == 400
    count_after = len(client.get("/api/ideas").json())
    assert count_after == count_before

def test_blank_category_returns_400(client):
    response = client.post("/api/ideas", json={"title": "Start a coding club", "category": ""})
    assert response.status_code == 400
    assert client.get("/api/ideas").json() == []

def test_missing_category_returns_400(client):
    response = client.post("/api/ideas", json={"title": "New idea"})
    assert response.status_code == 400
    assert client.get("/api/ideas").json() == []

def test_title_over_80_characters_returns_400(client):
    response = client.post("/api/ideas", json={"title": "a" * 81, "category": "clubs"})
    assert response.status_code == 400
    assert client.get("/api/ideas").json() == []

def test_created_idea_appears_in_list(client):
    created = client.post("/api/ideas", json={"title": "Campus garden", "category": "environment"}).json()
    ideas = client.get("/api/ideas").json()
    assert ideas == [created]

def test_sql_injection_text_is_saved_as_plain_text(client):
    bad_title = "x'); DROP TABLE ideas; --"
    response = client.post("/api/ideas", json={"title": bad_title, "category": "clubs"})
    assert response.status_code == 201
    ideas = client.get("/api/ideas").json()
    assert len(ideas) == 1
    assert ideas[0]["title"] == bad_title

def test_database_failure_returns_500_json(client, db_path):
    con = sqlite3.connect(db_path)
    con.execute("DROP TABLE ideas")
    con.commit()
    con.close()
    response = client.get("/api/ideas")
    assert response.status_code == 500
    assert response.json() == {"message": "Database error"}

def test_cors_allows_frontend_origin_only(client):
    allowed = client.get("/api/ideas", headers={"Origin": "http://localhost:5173"})
    assert allowed.headers.get("access-control-allow-origin") == "http://localhost:5173"
    blocked = client.get("/api/ideas", headers={"Origin": "http://evil.example.com"})
    assert "access-control-allow-origin" not in blocked.headers

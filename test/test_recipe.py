import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.fixture
def sample_recipe_payload():
    return {
        "name": "Ovos no Purgatório",
        "ingredients": ["2 ovos", "1 lata de tomate pelado"],
        "recipe": "Cozinhe os ingredientes e adicione os ovos.",
        "preparation_time": 25,
        "difficulty": "Fácil"
    }

@pytest.fixture
def created_recipe(sample_recipe_payload):
    response = client.post("/recipes/", json=sample_recipe_payload)
    return response.json()

def test_create_recipe(sample_recipe_payload):
    response = client.post("/recipes/", json=sample_recipe_payload)
    
    assert response.status_code == 201
    assert response.json()["name"] == sample_recipe_payload["name"]

def test_get_recipe(created_recipe):
    recipe_id = created_recipe["id"]
    response = client.get(f"/recipes/{recipe_id}")

    assert response.status_code == 200
    assert response.json()["name"] == created_recipe["name"]

def test_get_recipe_not_found():
    response = client.get("/recipes/-1")

    assert response.status_code == 404
    assert response.json() == {"detail": "Recipe not found"}

def test_create_recipe_missing_required_fields():
    invalid_payload = {
        "preparation_time": 15,
        "difficulty": "Fácil"
    }

    response = client.post("/recipes/", json=invalid_payload)

    assert response.status_code == 422

    errors = response.json()["detail"]
    missing_fields = [err["loc"][-1] for err in errors]

    assert "name" in missing_fields
    assert "ingredients" in missing_fields
    assert "recipe" in missing_fields

def test_create_recipe_invalid_data_types():
    invalid_payload = {
        "name": "Bolo de Cenoura",
        "ingredients": ["cenoura", "farinha"],
        "recipe": "Misture tudo",
        "preparation_time": "muito tempo",
        "difficulty": "Médio"
    }

    response = client.post("/recipes/", json=invalid_payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"][-1] == "preparation_time"
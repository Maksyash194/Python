import requests
import pytest
import uuid

base_url = "https://ru.yougile.com/api-v2"
API_KEY = "0wuzBCvCrPiXDuuY6jZKuC3a-xZ_Zd7yTuTmh2C1L013FZ9LKdLO6HhTjQwW208Y"
headers = {"Authorization": f"Bearer {API_KEY}",
           "Content-Type": "application/json"}

@pytest.fixture
def created_project():
    payload = {"title": f"Maxim-{uuid.uuid4().hex[:8]}", "users": {}}
    resp = requests.post(f"{base_url}/projects", json=payload, headers=headers)
    assert resp.status_code == 201, f"Создание: {resp.status_code} {resp.text}"
    project = {"id": resp.json()["id"], "title": payload["title"]}
    yield project
    requests.delete(f"{base_url}/projects/{project['id']}", headers=headers)

# Позитивный тест post

def test_create_project():
    payload = {"title": f"Maxim-{uuid.uuid4().hex[:8]}", "users": {}}
    resp = requests.post(f"{base_url}/projects", json=payload, headers=headers)
    assert resp.status_code == 201, f"Создание: {resp.status_code} {resp.text}"
    body = resp.json()
    assert "id" in body
    requests.delete(f"{base_url}/projects/{body['id']}", headers=headers)   

# Негативный тест post

def test_create_project_negative():
    resp = requests.post(f"{base_url}/projects", json={}, headers=headers)
    assert resp.status_code == 400, f"Ответ: {resp.status_code} {resp.text}"
    body = resp.json()
    assert "message" in body, f"Нет сообщения об ошибке: {body}"

# Позитивный тест get    

def test_get_project(created_project):
    resp = requests.get(
        f"{base_url}/projects/{created_project['id']}", headers=headers)
    assert resp.status_code == 200, f"Ответ: {resp.status_code} {resp.text}"
    assert resp.json()["title"] == created_project["title"]  

# Негативный тест get  

def test_get_project_negative():
    ID = "Sky"
    resp = requests.get(f"{base_url}/projects/{ID}", headers=headers)
    assert resp.status_code == 404, f"Ответ: {resp.status_code} {resp.text}"
    assert resp.json()["message"] == "Проект не найден" 

# Позитивный тест put

def test_update_project(created_project):
    new_title = f"Maxim123-{uuid.uuid4().hex[:8]}"
    resp = requests.put(
        f"{base_url}/projects/{created_project['id']}",
        json={"title": new_title}, headers=headers)
    assert resp.status_code == 200, f"Обновление: {resp.status_code} {resp.text}"  

# Негативный тест put

def test_update_project_negative():
    ID = "Pro"
    resp = requests.put(
        f"{base_url}/projects/{ID}",
        json={"title": "Не существует"}, headers=headers)
    assert resp.status_code == 404, f"Ответ: {resp.status_code} {resp.text}"
    assert resp.json()["message"] == "Проект не найден"


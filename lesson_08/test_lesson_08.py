import uuid
import pytest
import requests

base_url = "https://ru.yougile.com/api-v2"
API_KEY = ""
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


@pytest.fixture
def created_project():
    """Создаёт проект перед тестом и удаляет его после."""
    payload = {"title": f"Maxim-{uuid.uuid4().hex[:8]}", "users": {}}
    resp = requests.post(
        f"{base_url}/projects",
        json=payload,
        headers=headers,
    )
    assert resp.status_code == 201, f"Создание: {resp.status_code} {resp.text}"
    project = {"id": resp.json()["id"], "title": payload["title"]}
    yield project
    requests.delete(
        f"{base_url}/projects/{project['id']}",
        headers=headers,
    )


def test_create_project():
    payload = {"title": f"Maxim-{uuid.uuid4().hex[:8]}", "users": {}}
    resp = requests.post(
        f"{base_url}/projects",
        json=payload,
        headers=headers,
    )
    assert resp.status_code == 201, f"Создание: {resp.status_code} {resp.text}"
    body = resp.json()
    assert "id" in body
    requests.delete(
        f"{base_url}/projects/{body['id']}",
        headers=headers,
    )


def test_create_project_negative():
    resp = requests.post(
        f"{base_url}/projects",
        json={},
        headers=headers,
    )
    assert resp.status_code == 400, f"Ответ: {resp.status_code} {resp.text}"
    body = resp.json()
    assert "message" in body, f"Нет сообщения об ошибке: {body}"


def test_get_project(created_project):
    resp = requests.get(
        f"{base_url}/projects/{created_project['id']}",
        headers=headers,
    )
    assert resp.status_code == 200, f"Ответ: {resp.status_code} {resp.text}"
    assert resp.json()["title"] == created_project["title"]


def test_get_project_negative():
    ID = "Sky"
    resp = requests.get(
        f"{base_url}/projects/{ID}",
        headers=headers,
    )
    assert resp.status_code == 404, f"Ответ: {resp.status_code} {resp.text}"
    body = resp.json()
    assert body.get("message") == "Проект не найден", f"Неверный текст ошибки:{
        body.get('message')}"


def test_update_project(created_project):
    new_title = f"Maxim123-{uuid.uuid4().hex[:8]}"
    resp = requests.put(
        f"{base_url}/projects/{created_project['id']}",
        json={"title": new_title},
        headers=headers,
    )
    assert resp.status_code == 200, f"Обновление: {resp.status_code
                                                   }{resp.text}"

    resp = requests.get(
        f"{base_url}/projects/{created_project['id']}",
        headers=headers,
    )
    assert resp.status_code == 200
    assert resp.json()["title"] == new_title


def test_update_project_negative():
    ID = "Pro"
    payload = {"title": "Не существует"}
    resp = requests.put(
        f"{base_url}/projects/{ID}",
        json=payload,
        headers=headers,
    )
    assert resp.status_code == 404, f"Ответ: {resp.status_code
                                              }{resp.text}"
    body = resp.json()
    assert body.get("message") == "Проект не найден", f"Неверный текст ошибки:{
        body.get('message')}"

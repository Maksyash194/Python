import requests
import pytest

base_url = "https://ru.yougile.com/api-v2"
LOGIN = ""
PASSWORD = ""
API_KEY = ""
headers = {"Authorization": f"Bearer {API_KEY}",
           "Content-Type": "application/json"}


# Позитивный тест post

def test_create_project():
    global project_id
    payload = {
        "title": "Maxim",
        "users": {}
    }
    resp = requests.post(base_url + "/projects",json=payload, headers=headers)
    body = resp.json()
    assert resp.status_code == 201
    assert "id" in body
    project_id = body["id"]   


# Негативный тест post

def test_create_project_negative():
    payload = {}
    resp = requests.post(base_url + "/projects",json=payload, headers=headers)
    assert resp.status_code == 400


# Позитивный тест get    

def test_get_project():
    resp = requests.get(base_url + f"/projects/{project_id}",
    headers=headers)

    assert resp.status_code == 200
    body = resp.json()
    assert body["title"].startswith("Maxim")  


# Негативный тест get  

def test_get_project_negative():
    resp = requests.get(base_url + "/projects/546534",
    headers=headers)
    assert resp.status_code == 404  


# Позитивный тест put

def test_update_project():
    payload = {"title": "Maxim123"}
    resp = requests.put(base_url + f"/projects/{project_id}",json=payload, headers=headers)
    assert resp.status_code == 200
    resp = requests.get(base_url + f"/projects/{project_id}", headers=headers)
    assert resp.json()["title"].startswith("Maxim")  


# Негативный тест put

def test_update_project_negative():
    payload = {"title": "Не существует"}
    resp = requests.put(base_url + "/projects/065465",json=payload, headers=headers)
    assert resp.status_code == 404


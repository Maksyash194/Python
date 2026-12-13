import requests
import pytest

base_url = "https://ru.yougile.com/api-v2"
LOGIN = ""
PASSWORD = ""
API_KEY = ""
headers = {"Authorization": f"Bearer {API_KEY}",
           "Content-Type": "application/json"}


# Позитивный тест post
def test_auth():
    creds = {"login": LOGIN, 
             "password": PASSWORD}
    resp = requests.post(base_url + "/auth/companies", json=creds)
    assert resp.status_code == 200


# Негативный тест post
def test_auth_negative ():
    creds = {"login": LOGI, 
            "password": PASSWOR}
    resp = requests.post(base_url + "/auth/companies", json=creds)
    assert resp.status_code == 401

# Позитивный тест get
def test_users():
    resp = requests.get(base_url + "/users", headers=headers)
    body = resp.json()
    assert resp.status_code == 200
    assert len(body) > 0

# Негативный тест get
def test_users_negative():
    def test_users_negative():
        resp = requests.get(base_url + "/users/&", headers=headers)
    assert resp.status_code == 404

# Позитивный тест put
def test_status():
    payload = {"emoji": "🤧", "text": "Болею"}
    resp = requests.put(base_url + "/users/me/custom-status",
                        json=payload, headers=headers)
    assert resp.status_code == 200

# Негативный тест put    
def test_status_negative():
    payload = {"wrong_field": "значение"}
    resp = requests.put(base_url + "/users/me/custom-status",
                        json=payload, headers=headers)
    assert resp.status_code == 200


   



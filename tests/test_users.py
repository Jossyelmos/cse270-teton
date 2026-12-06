import requests


def test_users_endpoint():
    url = "http://127.0.0.1:8000/users/"

    params = {
        "username": "admin",
        "password": "qwerty"
    }

    response = requests.get(url, params=params)

    assert response.status_code == 200
    assert response.text == ""




import requests


def test_users_endpoint():
    url = "http://127.0.0.1:8000/users/"

    params = {
        "username": "admin",
        "password": "qwerty"
    }

    response = requests.get(url, params=params)

    assert response.status_code == 200
    assert response.text == ""


def test_users_endpoint_admin_password():
    url = "http://127.0.0.1:8000/users/"

    params = {
        "username": "admin",
        "password": "admin"
    }

    response = requests.get(url, params=params)

    assert response.status_code == 401

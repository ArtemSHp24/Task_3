import requests
import random
import string

BASE_URL = "https://stellarburgers.education-services.ru/api"


def generate_user_data():
    rnd = ''.join(random.choices(string.ascii_lowercase, k=6))
    return {
        "email": f"test_{rnd}@mail.ru",
        "password": "Password123!",
        "name": "TestUser"
    }


def create_user():
    payload = generate_user_data()
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    assert response.status_code == 200

    response_data = response.json()
    access_token = response_data.get("accessToken")

    return {
        "email": payload["email"],
        "password": payload["password"],
        "accessToken": access_token
    }


def delete_user(token):
    headers = {"Authorization": token}
    response = requests.delete(f"{BASE_URL}/auth/user", headers=headers)
    assert response.status_code == 202

import requests
import pytest
#ntcn
BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():
    """GET запрос - получить пост"""
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200

    data = response.json()
    assert "id" in data
    assert "title" in data
    assert "body" in data
    assert data["id"] == 1
    print("✓ GET test passed")


def test_create_post():
    """POST запрос - создать пост"""
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert data["id"] == 101  # jsonplaceholder всегда возвращает id=101 для новых постов
    print("✓ POST test passed")


def test_update_post():
    """PUT запрос - обновить пост"""
    payload = {
        "title": "updated title",
        "body": "updated body",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["id"] == 1  # ID остаётся тем же
    print("✓ PUT test passed")


def run_all_tests():
    """Запуск всех тестов"""
    test_get_post()
    test_create_post()
    test_update_post()
    print("\n Все тесты успешно пройдены!")


if __name__ == "__main__":

    run_all_tests()

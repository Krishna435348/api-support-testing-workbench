
import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"


@pytest.fixture(autouse=True)
def reset_test_data():
    response = requests.post(f"{BASE_URL}/reset", timeout=5)
    assert response.status_code == 200
    yield
    requests.post(f"{BASE_URL}/reset", timeout=5)


def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=5)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)


def test_get_invalid_post():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=5)
    assert response.status_code == 404


def test_create_post():
    payload = {
        "title": "API Testing Project",
        "body": "Learning API automation with Pytest",
        "userId": 1
    }
    response = requests.post(
        f"{BASE_URL}/posts", json=payload, timeout=5
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]


def test_create_post_missing_title():
    response = requests.post(
        f"{BASE_URL}/posts",
        json={"body": "No title"},
        timeout=5
    )
    assert response.status_code == 400


def test_update_post():
    payload = {
        "title": "Updated API Testing Project",
        "body": "Testing PUT request using Pytest",
        "userId": 1
    }
    response = requests.put(
        f"{BASE_URL}/posts/1", json=payload, timeout=5
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]


def test_update_missing_post():
    response = requests.put(
        f"{BASE_URL}/posts/9999",
        json={"title": "Missing"},
        timeout=5
    )
    assert response.status_code == 404


def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=5)
    assert response.status_code == 200

    check = requests.get(f"{BASE_URL}/posts/1", timeout=5)
    assert check.status_code == 404


def test_delete_missing_post():
    response = requests.delete(f"{BASE_URL}/posts/9999", timeout=5)
    assert response.status_code == 404


def test_post_response_structure():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=5)
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert isinstance(data["id"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)
    assert isinstance(data["userId"], int)


def test_response_time():
    response_times = []

    for _ in range(5):
        response = requests.get(f"{BASE_URL}/posts/1", timeout=5)
        assert response.status_code == 200
        response_times.append(response.elapsed.total_seconds())

    average_time = sum(response_times) / len(response_times)
    print(f"Response times: {response_times}")
    print(f"Average: {average_time:.3f} seconds")

    assert average_time < 2

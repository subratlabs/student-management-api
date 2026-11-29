from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def get_auth_headers():
    response = client.post(
        "/auth/login",
        json={
            "email": "subrat.test@example.com",
            "password": "TestPass123!",
        },
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_get_courses():
    headers = get_auth_headers()

    response = client.get("/courses/", headers=headers)

    assert response.status_code == 200
    assert isinstance(response.json(), list)



def test_get_course_not_found():
    headers = get_auth_headers()
    
    response = client.get("/courses/999999999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Course not found"



def test_search_courses():
    headers = get_auth_headers()
    
    response = client.get("/courses/?search=FastAPI", headers=headers)

    assert response.status_code == 200
    assert isinstance(response.json(), list)



def test_courses_pagination():
    headers = get_auth_headers()
    
    response = client.get("/courses/?skip=0&limit=5", headers=headers)

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) <= 5



def test_courses_negative_skip():
    headers = get_auth_headers()
    
    response = client.get("/courses/?skip=-1&limit=10", headers=headers)

    assert response.status_code == 422


def test_courses_limit_too_high():
    headers = get_auth_headers()
    
    response = client.get("/courses/?skip=0&limit=101", headers=headers)

    assert response.status_code == 422
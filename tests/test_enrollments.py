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


def test_enroll_missing_student():
    headers = get_auth_headers()

    response = client.post(
        "/students/999999999/courses/1", headers=headers
    )

    assert response.status_code == 404



def test_enroll_missing_course():
    headers = get_auth_headers()

    response = client.post(
        "/students/2/courses/999999999", headers=headers
    )

    assert response.status_code == 404


def test_duplicate_enrollment():
    headers = get_auth_headers()

    first_response = client.post(
        "/students/3/courses/3",
        headers=headers,
    )

    assert first_response.status_code in (201, 409)

    second_response = client.post(
        "/students/3/courses/3",
        headers=headers,
    )

    assert second_response.status_code == 409

def test_get_student_courses():
    headers = get_auth_headers()

    response = client.get(
        "/students/3/courses",
        headers=headers,
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_course_students():
    headers = get_auth_headers()

    response = client.get("/students/courses/3/students", headers=headers)

    assert response.status_code == 200
    assert isinstance(response.json(), list)



def test_get_courses_for_missing_student():
    headers = get_auth_headers()

    response = client.get("/students/999999999/courses", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not found"



def test_get_students_for_missing_course():
    headers = get_auth_headers()

    response = client.get("/students/courses/999999999/students", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Course not found"
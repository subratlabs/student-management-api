from fastapi import Depends, FastAPI
from app.routers.students import router as students_router
from app.routers.courses import router as courses_router
from app.routers.enrollments import router as enrollments_router
from app.routers.auth import router as auth_router
from app.auth_dependencies import get_current_user
from app.models.user import User


app = FastAPI(
    title="Student Management API",
    description="A REST API to manage students and courses.",
    version="1.0.0",
)

app.include_router(enrollments_router)
app.include_router(students_router)
app.include_router(courses_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Student Management API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/auth/me")
def read_current_user(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "is_active": current_user.is_active,
    }
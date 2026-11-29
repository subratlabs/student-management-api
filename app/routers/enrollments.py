from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.student import Student
from app.models.course import Course
from app.models.enrollment import Enrollment
from app.auth_dependencies import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/students",
    tags=["Enrollments"],
)


@router.post(
    "/{student_id}/courses/{course_id}",
    status_code=status.HTTP_201_CREATED,
)
def enroll_student(
    student_id: int,
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),

):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )

    course = db.get(Course, course_id)

    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found",
        )

    enrollment = Enrollment(
        student_id=student_id,
        course_id=course_id,
    )

    db.add(enrollment)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student is already enrolled in this course.",
        )

    return {
        "message": "Student enrolled successfully",
        "student_id": student_id,
        "course_id": course_id,
    }



@router.get("/{student_id}/courses")
def get_student_courses(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )

    return [
        {
            "id": course.id,
            "title": course.title,
            "description": course.description,
        }
        for course in student.courses
    ]


@router.get("/courses/{course_id}/students")
def get_course_students(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = db.get(Course, course_id)

    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found",
        )

    return [
        {
            "id": student.id,
            "name": student.name,
            "email": student.email,
            "age": student.age,
        }
        for student in course.students
    ]




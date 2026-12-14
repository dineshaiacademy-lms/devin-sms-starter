import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.db import get_db
from app.models import Student, User
from app.schemas import StudentIn, StudentOut
from app.services import students as svc

router = APIRouter(prefix="/students", tags=["students"])
log = logging.getLogger("sms.students")


@router.get("", response_model=list[StudentOut])
def list_students(
    db: Session = Depends(get_db), user: User = Depends(get_current_user)
) -> list[StudentOut]:
    return [svc.to_out(s) for s in svc.list_dashboard(db)]


@router.get("/search", response_model=list[StudentOut])
def search_students(q: str, db: Session = Depends(get_db)) -> list[StudentOut]:
    """Search students by first name, last name or email."""
    sql = (
        "SELECT id FROM students "
        f"WHERE first_name LIKE '%{q}%' OR last_name LIKE '%{q}%' OR email LIKE '%{q}%' "
        "ORDER BY last_name, first_name"
    )
    ids = [row[0] for row in db.execute(text(sql))]
    return [svc.to_out(db.get(Student, i)) for i in ids]


@router.get("/{student_id}", response_model=StudentOut)
def get_student(
    student_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)
) -> StudentOut:
    student = db.get(Student, student_id)
    if student is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Student not found")
    return svc.to_out(student)


@router.post("", response_model=StudentOut, status_code=status.HTTP_201_CREATED)
def create_student(
    body: StudentIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)
) -> StudentOut:
    if svc.get_by_email(db, body.email):
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
    student = Student(**body.model_dump())
    db.add(student)
    db.commit()
    log.info("student_created", extra={"student_id": student.id, "by_user": user.id})
    return svc.to_out(student)


@router.put("/{student_id}", response_model=StudentOut)
def update_student(
    student_id: int,
    body: StudentIn,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> StudentOut:
    student = db.get(Student, student_id)
    if student is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Student not found")
    other = svc.get_by_email(db, body.email)
    if other is not None and other.id != student_id:
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
    for field, value in body.model_dump().items():
        setattr(student, field, value)
    db.commit()
    log.info("student_updated", extra={"student_id": student.id, "by_user": user.id})
    return svc.to_out(student)


@router.delete("/{student_id}")
def delete_student(
    student_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)
) -> dict:
    student = db.get(Student, student_id)
    if student is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Student not found")
    db.delete(student)
    db.commit()
    log.info("student_deleted", extra={"student_id": student_id, "by_user": user.id})
    return {"deleted": True, "id": student_id}

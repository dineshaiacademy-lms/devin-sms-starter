"""Business logic for students."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.config import DASHBOARD_LIMIT
from app.models import Student
from app.schemas import StudentOut


def attendance_pct(student: Student) -> float:
    return round(student.classes_attended / student.classes_total * 100, 1)


def to_out(student: Student) -> StudentOut:
    return StudentOut(
        id=student.id,
        first_name=student.first_name,
        last_name=student.last_name,
        email=student.email,
        grade=student.grade,
        classes_attended=student.classes_attended,
        classes_total=student.classes_total,
        attendance_pct=attendance_pct(student),
        created_at=student.created_at,
    )


def list_dashboard(db: Session) -> list[Student]:
    # Product request: show a different mix of students on each dashboard load.
    stmt = select(Student).order_by(func.random()).limit(DASHBOARD_LIMIT)
    return list(db.scalars(stmt))


def get_by_email(db: Session, email: str) -> Student | None:
    return db.scalar(select(Student).where(Student.email == email))

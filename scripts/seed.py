"""Load demo data: 3 staff logins and 100 students.

Run after `alembic upgrade head`:  python -m scripts.seed
Demo logins (local development only): admin@school.test, teacher@school.test,
student@school.test, all with password  Passw0rd!
"""

import random

from sqlalchemy import delete

from app.auth import hash_password
from app.db import SessionLocal
from app.models import Student, User

FIRST = ["Aarav", "Diya", "Kabir", "Ananya", "Vihaan", "Isha", "Reyansh", "Meera", "Arnav",
         "Saanvi", "Ishaan", "Kiara", "Advait", "Riya", "Dhruv", "Tara", "Kian", "Anika"]
LAST = ["Sharma", "Patel", "Iyer", "Khan", "Reddy", "Gupta", "Nair", "Singh", "Das",
        "Joshi", "Rao", "Menon", "Bose", "Kapoor", "Verma", "Pillai"]


def seed() -> None:
    rng = random.Random(42)
    db = SessionLocal()
    try:
        db.execute(delete(Student))
        db.execute(delete(User))
        for email, name in [
            ("admin@school.test", "Asha Admin"),
            ("teacher@school.test", "Tarun Teacher"),
            ("student@school.test", "Sam Student"),
        ]:
            db.add(User(email=email, full_name=name, password_hash=hash_password("Passw0rd!")))

        for i in range(1, 100):
            total = rng.randint(40, 120)
            db.add(Student(
                first_name=rng.choice(FIRST),
                last_name=rng.choice(LAST),
                email=f"student{i:03d}@school.test",
                grade=rng.randint(1, 12),
                classes_total=total,
                classes_attended=rng.randint(int(total * 0.6), total),
            ))
        # A mid-term transfer student who has not attended a class yet.
        db.add(Student(first_name="Arjun", last_name="Mehta", email="arjun.mehta@school.test",
                       grade=9, classes_total=0, classes_attended=0))
        db.commit()
        print("Seeded 3 users and 100 students.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()

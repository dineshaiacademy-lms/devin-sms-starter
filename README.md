# Student Management System: Devin practice repository

This is the practice codebase for the course **AI-Native Software Engineering with
Devin** by Dinesh AI Academy. Every lab in the course runs against this repository.

The app is deliberately half-built. It has a real bug, a weak test, gaps in its
security and features still to add. Your job during the course is to find and fix
those problems by delegating the work to Devin, then reviewing what Devin produces.

> Do not fix anything before the lab that asks for it. The labs depend on the
> starting state.

## Stack

| Layer | Technology |
|---|---|
| API | Python 3.12+, FastAPI (dependency versions pinned; verified on Python 3.14 and 3.15) |
| Database | SQLite for local work, PostgreSQL in CI (SQLAlchemy 2) |
| Migrations | Alembic (`migrations/`) |
| Auth | JWT bearer tokens |
| Frontend | Plain HTML and JavaScript in `frontend/` (no build step) |
| Tests | pytest |
| CI | GitHub Actions: lint, migrations up/down/up, tests on every PR |
| Logs | JSON lines on stdout (`app/logging_config.py`) |

## Run it locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env            # optional; defaults work for local use

alembic upgrade head            # create the database schema
python -m scripts.seed          # 3 demo logins and 100 students
uvicorn app.main:app --reload   # open http://127.0.0.1:8000
```

Demo logins (local only): `admin@school.test`, `teacher@school.test`,
`student@school.test`, password `Passw0rd!`.

API docs: http://127.0.0.1:8000/docs

## Run the checks

```bash
ruff check .
pytest
alembic downgrade base && alembic upgrade head   # migration round trip
```

PostgreSQL instead of SQLite: `docker compose up -d db`, then set
`DATABASE_URL=postgresql+psycopg://sms:sms@localhost:5432/sms` and
`pip install "psycopg[binary]"`.

## Project layout

```text
app/
  main.py              FastAPI app, request logging middleware, static frontend
  config.py            settings from environment variables
  db.py                engine, session, Base
  models.py            User, Student
  schemas.py           request/response models and validation
  auth.py              password hashing, JWT, get_current_user
  logging_config.py    JSON log formatter
  routers/             HTTP endpoints (auth, students)
  services/            business logic (students)
migrations/            Alembic migrations
scripts/seed.py        demo data
tests/                 pytest suite
frontend/              HTML/JS client
logs/                  sample production-like logs used in labs
docs/backlog.md        user stories and bugs used in the labs
.github/workflows/     CI
```

## Set up for the course (Lab 0)

1. Fork this repository to your own GitHub account. On the fork page, **untick
   "Copy the `main` branch only"**: Lab 5 needs the `lab5/student-search` branch.
   (Already forked with main only? Run
   `git fetch upstream lab5/student-search && git push origin upstream/lab5/student-search:refs/heads/lab5/student-search`.)
2. In Devin, connect GitHub and give Devin access to **your fork only**, not to
   all of your repositories.
3. Set up Devin's environment for the fork (Devin web app, environment / repo setup):
   let Devin generate the blueprint, check it installs `requirements.txt` and
   `requirements-dev.txt`, and build the snapshot. Sessions then boot ready to test.
4. Start a Devin session on your fork and ask it to install dependencies, run
   the migrations, seed the database and run the tests. Save the session link
   and a screenshot of the passing tests.

There is no `AGENTS.md` in this repository yet. You write it in Lab 2.

## Licence

MIT, for teaching use.

"""Runtime settings, read from environment variables."""

import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./sms.db")

# Local-development fallback so the app starts without a .env file.
JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "60"))

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Number of students shown on the dashboard list.
DASHBOARD_LIMIT = 20

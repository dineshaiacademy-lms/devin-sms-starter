"""Request and response models."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class StudentIn(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: str = Field(pattern=EMAIL_PATTERN, max_length=255)
    grade: int = Field(ge=1, le=12)
    classes_attended: int = Field(default=0, ge=0)
    classes_total: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def attended_not_more_than_total(self):
        if self.classes_attended > self.classes_total:
            raise ValueError("classes_attended cannot exceed classes_total")
        return self


class StudentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    email: str
    grade: int
    classes_attended: int
    classes_total: int
    attendance_pct: float
    created_at: datetime


class LoginIn(BaseModel):
    email: str
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

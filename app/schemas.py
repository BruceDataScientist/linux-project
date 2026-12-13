import re
from datetime import date, datetime
from typing import Any

from pydantic import BaseModel, EmailStr, Field, field_validator


class StudentBase(BaseModel):
    student_name: str = Field(min_length=1, max_length=100)
    date_of_birth: date
    gender: str = Field(min_length=1, max_length=30)
    class_name: str = Field(min_length=1, max_length=50)
    section: str = Field(min_length=1, max_length=20)
    parent_name: str = Field(min_length=1, max_length=100)
    contact_number: str = Field(min_length=7, max_length=25)
    email: EmailStr | None = None
    address: str | None = Field(default=None, max_length=1000)

    @field_validator(
        "student_name",
        "gender",
        "class_name",
        "section",
        "parent_name",
        mode="before",
    )
    @classmethod
    def trim_required_text(cls, value: Any) -> Any:
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise ValueError("This field must not be blank")
        return value

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Date of birth cannot be in the future")
        return value

    @field_validator("contact_number", mode="before")
    @classmethod
    def validate_contact_number(cls, value: Any) -> Any:
        if isinstance(value, str):
            value = value.strip()
            if not re.fullmatch(r"\+?[0-9][0-9\s().-]{5,23}", value):
                raise ValueError("Contact number contains invalid characters or format")
            digit_count = sum(character.isdigit() for character in value)
            if not 7 <= digit_count <= 15:
                raise ValueError("Contact number must contain 7 to 15 digits")
        return value

    @field_validator("address", mode="before")
    @classmethod
    def normalize_address(cls, value: Any) -> Any:
        if isinstance(value, str):
            value = value.strip()
            return value or None
        return value


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentRead(StudentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

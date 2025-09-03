from datetime import datetime
from pydantic import BaseModel, EmailStr


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


class MeetingCreate(BaseModel):
    title: str
    transcript: str


class MeetingOut(BaseModel):
    id: int
    title: str
    status: str
    summary: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True



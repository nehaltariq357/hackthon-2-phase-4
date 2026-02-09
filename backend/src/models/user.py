from sqlmodel import SQLModel, Field
from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
import uuid

# User model for database following data model specification
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True, alias="user_id")
    email: str = Field(sa_column_kwargs={"unique": True})
    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    hashed_password: str = Field()
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = Field(default=None)

    @validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email format')
        return v


class UserCreate(SQLModel):
    email: str
    password: str
    username: Optional[str] = None


class UserLogin(SQLModel):
    email: str
    password: str


class UserPublic(SQLModel):
    id: str
    email: str
    is_active: bool


class UserRead(SQLModel):
    id: str
    email: str
    username: Optional[str]
    created_at: datetime
    last_login: Optional[datetime]
    is_active: bool


class UserUpdate(SQLModel):
    email: Optional[str] = None
    username: Optional[str] = None
    last_login: Optional[datetime] = None
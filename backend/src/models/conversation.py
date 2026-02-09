from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid

# Conversation model following data model specification
class Conversation(SQLModel, table=True):
    __tablename__ = "conversations"

    conversation_id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id")
    title: Optional[str] = Field(default=None, max_length=100)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    status: str = Field(default="active")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if 'title' in kwargs and kwargs['title'] and (len(kwargs['title']) < 1 or len(kwargs['title']) > 100):
            raise ValueError("Title length must be between 1 and 100 characters if provided")
        if 'status' in kwargs and kwargs['status'] not in ['active', 'archived']:
            raise ValueError("Status must be either 'active' or 'archived'")


class ConversationCreate(SQLModel):
    user_id: str
    title: Optional[str] = None
    status: Optional[str] = "active"


class ConversationRead(SQLModel):
    conversation_id: str
    user_id: str
    title: Optional[str]
    created_at: datetime
    updated_at: datetime
    status: str


class ConversationUpdate(SQLModel):
    title: Optional[str] = None
    status: Optional[str] = None
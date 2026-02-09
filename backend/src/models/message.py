from sqlmodel import SQLModel, Field, Column
from sqlalchemy import JSON
from typing import Optional, Dict, Any
from datetime import datetime
import uuid

# Message model following data model specification
class Message(SQLModel, table=True):
    __tablename__ = "messages"

    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    conversation_id: str = Field(foreign_key="conversations.conversation_id")
    sender_type: str = Field()  # 'user' or 'agent'
    sender_id: str
    content: str = Field(max_length=4000)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    message_type: str = Field(default="text")  # 'text', 'tool_call', 'tool_response', 'system'
    tool_call_data: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if 'sender_type' in kwargs and kwargs['sender_type'] not in ['user', 'agent']:
            raise ValueError("Sender type must be either 'user' or 'agent'")
        if 'message_type' in kwargs and kwargs['message_type'] not in ['text', 'tool_call', 'tool_response', 'system']:
            raise ValueError("Message type must be one of 'text', 'tool_call', 'tool_response', 'system'")
        if 'content' in kwargs and (len(kwargs['content']) < 1 or len(kwargs['content']) > 4000):
            raise ValueError("Content length must be between 1 and 4000 characters")


class MessageCreate(SQLModel):
    conversation_id: str
    sender_type: str
    sender_id: str
    content: str
    message_type: Optional[str] = "text"
    tool_call_data: Optional[Dict[str, Any]] = None


class MessageRead(SQLModel):
    message_id: str
    conversation_id: str
    sender_type: str
    sender_id: str
    content: str
    timestamp: datetime
    message_type: str
    tool_call_data: Optional[Dict[str, Any]]
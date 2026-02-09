"""
Service for managing messages
"""
from sqlmodel import Session, select
from typing import Optional
from uuid import UUID
from fastapi import HTTPException, status

from src.models.message import Message, MessageCreate


class MessageService:
    @classmethod
    def create_message(cls, db_session: Session, message_create: MessageCreate) -> Message:
        """Create a new message"""
        db_message = Message(
            conversation_id=message_create.conversation_id,
            sender_type=message_create.sender_type,
            sender_id=message_create.sender_id,
            content=message_create.content,
            message_type=message_create.message_type,
            tool_call_data=message_create.tool_call_data
        )

        db_session.add(db_message)
        db_session.commit()
        db_session.refresh(db_message)

        return db_message

    @classmethod
    def get_messages_by_conversation_id(cls, db_session: Session, conversation_id: str) -> list[Message]:
        """Get all messages for a conversation"""
        statement = select(Message).where(Message.conversation_id == conversation_id).order_by(Message.timestamp)
        messages = db_session.exec(statement).all()
        return messages
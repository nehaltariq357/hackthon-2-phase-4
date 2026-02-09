"""
Service for managing conversations
"""
from sqlmodel import Session, select
from typing import Optional
from uuid import UUID
from fastapi import HTTPException, status

from src.models.conversation import Conversation, ConversationCreate


class ConversationService:
    @classmethod
    def create(cls, db_session: Session, conversation_create: ConversationCreate) -> Conversation:
        """Create a new conversation"""
        db_conversation = Conversation(
            user_id=conversation_create.user_id,
            title=conversation_create.title,
            status=conversation_create.status
        )

        db_session.add(db_conversation)
        db_session.commit()
        db_session.refresh(db_conversation)

        return db_conversation

    @classmethod
    def get_by_id(cls, db_session: Session, conversation_id: str) -> Optional[Conversation]:
        """Get conversation by ID"""
        statement = select(Conversation).where(Conversation.conversation_id == conversation_id)
        conversation = db_session.exec(statement).first()
        return conversation

    @classmethod
    def get_by_user_id(cls, db_session: Session, user_id: str) -> list[Conversation]:
        """Get all conversations for a user"""
        statement = select(Conversation).where(Conversation.user_id == user_id)
        conversations = db_session.exec(statement).all()
        return conversations
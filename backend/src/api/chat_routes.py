"""
Chat API endpoint for the AI-powered todo chatbot
Implements the stateless chat flow as specified in the requirements
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session
from typing import Dict, Any
import jwt
from datetime import datetime
import uuid

from src.database import get_session
from src.services.auth_service import AuthService
from src.services.openai_chat_service import OpenAIChatService
from src.models.message import MessageCreate

router = APIRouter(prefix="/api", tags=["chat"])
security = HTTPBearer()


@router.post("/{user_id}/chat")
async def chat_endpoint(
    user_id: str,
    message_request: Dict[str, Any],
    token: HTTPAuthorizationCredentials = Depends(security),
    db_session: Session = Depends(get_session)
):
    """
    Main chat endpoint that processes user messages and returns AI responses
    Flow:
    1. Verify JWT
    2. Ensure token user_id matches path user_id
    3. Load conversation (create if missing)
    4. Store user message
    5. Run agent
    6. Store assistant message
    7. Return response text
    """
    try:
        # Step 1: Verify JWT
        payload = AuthService.decode_access_token(token.credentials)
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token"
            )

        # Step 2: Ensure token user_id matches path user_id
        token_user_id = payload.get("user_id")
        if str(token_user_id) != str(user_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Token user_id does not match request user_id"
            )

        # Extract the user message from the request
        user_message = message_request.get("message", "")
        if not user_message:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Message content is required"
            )

        # Create or get conversation ID from request or generate new one
        conversation_id = message_request.get("conversation_id", str(uuid.uuid4()))

        # Step 3-7: Process the message using OpenAIChatService
        chat_service = OpenAIChatService(db_session)
        response_content = chat_service.process_message(
            user_id=user_id,
            conversation_id=conversation_id,
            user_message=user_message
        )

        return {
            "conversation_id": conversation_id,
            "response": response_content,
            "timestamp": datetime.utcnow().isoformat()
        }

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
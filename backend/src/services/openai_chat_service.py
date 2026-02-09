"""
Enhanced AI Agent using OpenAI's Chat Completions API with function calling
Integrates with MCP-style tools to perform task management operations
"""
from typing import List, Dict, Any, Optional
import json
import os
from datetime import datetime
from sqlmodel import Session
from openai import OpenAI

from src.mcp.tools import add_task, list_tasks, complete_task, update_task, delete_task
from src.models.conversation import Conversation
from src.models.message import Message, MessageCreate
from src.services.conversation_service import ConversationService
from src.services.message_service import MessageService


class OpenAIChatService:
    """
    Enhanced chat service using OpenAI's function calling for natural language understanding
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # Define available functions for OpenAI
        self.functions = [
            {
                "name": "add_task",
                "description": "Create a new task for the user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {
                            "type": "string",
                            "description": "The title of the task"
                        },
                        "description": {
                            "type": "string",
                            "description": "Optional description of the task"
                        }
                    },
                    "required": ["title"]
                }
            },
            {
                "name": "list_tasks",
                "description": "List all tasks for the user, optionally filtered by status",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "status": {
                            "type": "string",
                            "enum": ["pending", "completed"],
                            "description": "Filter tasks by status (optional)"
                        }
                    }
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as completed",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {
                            "type": "string",
                            "description": "The ID of the task to complete"
                        }
                    },
                    "required": ["task_id"]
                }
            },
            {
                "name": "update_task",
                "description": "Update a task's title or description",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {
                            "type": "string",
                            "description": "The ID of the task to update"
                        },
                        "title": {
                            "type": "string",
                            "description": "New title for the task (optional)"
                        },
                        "description": {
                            "type": "string",
                            "description": "New description for the task (optional)"
                        }
                    },
                    "required": ["task_id"]
                }
            },
            {
                "name": "delete_task",
                "description": "Delete a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {
                            "type": "string",
                            "description": "The ID of the task to delete"
                        }
                    },
                    "required": ["task_id"]
                }
            }
        ]

    def process_message(self, user_id: str, conversation_id: str, user_message: str) -> str:
        """
        Process a user message using OpenAI and return an AI response
        """
        # Create or get conversation
        conversation = self._get_or_create_conversation(user_id, conversation_id)

        # Store user message
        user_msg = MessageCreate(
            conversation_id=conversation.conversation_id,
            sender_type="user",
            sender_id=user_id,
            content=user_message
        )
        self._store_message(user_msg)

        # Get conversation history for context
        history = self._get_conversation_history(conversation.conversation_id)

        # Process with OpenAI
        response_content = self._process_with_openai(user_message, user_id, history)

        # Store assistant message
        assistant_msg = MessageCreate(
            conversation_id=conversation.conversation_id,
            sender_type="agent",
            sender_id="ai_assistant",
            content=response_content
        )
        self._store_message(assistant_msg)

        return response_content

    def _get_or_create_conversation(self, user_id: str, conversation_id: str) -> Conversation:
        """Get existing conversation or create a new one"""
        conversation = ConversationService.get_by_id(self.db_session, conversation_id)

        if not conversation:
            from src.models.conversation import ConversationCreate
            conv_create = ConversationCreate(user_id=user_id)
            conversation = ConversationService.create(self.db_session, conv_create)

        return conversation

    def _store_message(self, message_create: MessageCreate) -> Message:
        """Store a message in the database"""
        return MessageService.create_message(self.db_session, message_create)

    def _get_conversation_history(self, conversation_id: str, limit: int = 10) -> List[Dict[str, str]]:
        """Get recent conversation history for context"""
        messages = MessageService.get_messages_by_conversation_id(self.db_session, conversation_id)

        # Convert to OpenAI format (last N messages)
        history = []
        for msg in messages[-limit:]:
            role = "user" if msg.sender_type == "user" else "assistant"
            history.append({"role": role, "content": msg.content})

        return history

    def _process_with_openai(self, user_message: str, user_id: str, history: List[Dict[str, str]]) -> str:
        """Process message using OpenAI with function calling"""
        try:
            # Build messages for OpenAI
            messages = [
                {
                    "role": "system",
                    "content": "You are a helpful task management assistant. You can help users create, list, update, complete, and delete tasks. Be friendly and conversational. When users ask to perform actions, use the available functions to help them."
                }
            ]

            # Add conversation history
            messages.extend(history)

            # Add current user message
            messages.append({"role": "user", "content": user_message})

            # Call OpenAI with function calling
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                functions=self.functions,
                function_call="auto"
            )

            message = response.choices[0].message

            # Check if OpenAI wants to call a function
            if message.function_call:
                function_name = message.function_call.name
                function_args = json.loads(message.function_call.arguments)

                # Execute the function
                function_response = self._execute_function(function_name, user_id, function_args)

                # Send function response back to OpenAI for natural language response
                messages.append({
                    "role": "assistant",
                    "content": None,
                    "function_call": {
                        "name": function_name,
                        "arguments": message.function_call.arguments
                    }
                })
                messages.append({
                    "role": "function",
                    "name": function_name,
                    "content": json.dumps(function_response)
                })

                # Get final response from OpenAI
                second_response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=messages
                )

                return second_response.choices[0].message.content
            else:
                # No function call, return direct response
                return message.content

        except Exception as e:
            return f"I encountered an error processing your request: {str(e)}. Please try again."

    def _execute_function(self, function_name: str, user_id: str, args: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the requested function"""
        try:
            if function_name == "add_task":
                return add_task(
                    self.db_session,
                    user_id,
                    args.get("title"),
                    args.get("description")
                )
            elif function_name == "list_tasks":
                return list_tasks(
                    self.db_session,
                    user_id,
                    args.get("status")
                )
            elif function_name == "complete_task":
                return complete_task(
                    self.db_session,
                    user_id,
                    args.get("task_id")
                )
            elif function_name == "update_task":
                return update_task(
                    self.db_session,
                    user_id,
                    args.get("task_id"),
                    args.get("title"),
                    args.get("description")
                )
            elif function_name == "delete_task":
                return delete_task(
                    self.db_session,
                    user_id,
                    args.get("task_id")
                )
            else:
                return {"success": False, "error": f"Unknown function: {function_name}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

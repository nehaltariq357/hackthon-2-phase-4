"""
Basic AI Agent using OpenAI's Functions API for minimal token usage
Integrates with MCP-style tools to perform task management operations
"""
from typing import List, Dict, Any
import json
from datetime import datetime
from sqlmodel import Session
from uuid import UUID

from src.mcp.tools import add_task, list_tasks, complete_task, update_task, delete_task
from src.models.conversation import Conversation
from src.models.message import Message, MessageCreate
from src.services.conversation_service import ConversationService


class ChatService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def process_message(self, user_id: str, conversation_id: str, user_message: str) -> str:
        """
        Process a user message and return an AI response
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

        # Determine intent and call appropriate tool
        response_content = self._process_with_tools(user_message, user_id)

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
        from src.services.conversation_service import ConversationService

        # Try to get existing conversation
        conversation = ConversationService.get_by_id(self.db_session, conversation_id)

        if not conversation:
            # Create new conversation
            from src.models.conversation import ConversationCreate
            conv_create = ConversationCreate(user_id=user_id)
            conversation = ConversationService.create(self.db_session, conv_create)

        return conversation

    def _store_message(self, message_create: MessageCreate) -> Message:
        """Store a message in the database"""
        from src.services.message_service import MessageService
        return MessageService.create_message(self.db_session, message_create)

    def _process_with_tools(self, user_message: str, user_id: str) -> str:
        """Process message using tools and return response"""
        # Simple intent recognition
        user_message_lower = user_message.lower().strip()

        # Check for various intents
        if any(word in user_message_lower for word in ["add", "create", "new", "make"]):
            return self._handle_add_task_intent(user_message, user_id)
        elif any(word in user_message_lower for word in ["list", "show", "display", "view"]):
            return self._handle_list_tasks_intent(user_message, user_id)
        elif any(word in user_message_lower for word in ["complete", "done", "finish", "completed"]):
            return self._handle_complete_task_intent(user_message, user_id)
        elif any(word in user_message_lower for word in ["update", "change", "modify", "edit"]):
            return self._handle_update_task_intent(user_message, user_id)
        elif any(word in user_message_lower for word in ["delete", "remove"]):
            return self._handle_delete_task_intent(user_message, user_id)
        else:
            # Default response for unrecognized intents
            return f"I understand you said: '{user_message}'. You can ask me to add, list, complete, update, or delete tasks."

    def _handle_add_task_intent(self, user_message: str, user_id: str) -> str:
        """Handle add task intent"""
        try:
            # Extract task title (simple approach - find everything after "add" or "create")
            import re

            # Look for patterns like "add [task title]" or "create [task title]"
            patterns = [
                r'(?:add|create|make)\s+(?:a\s+)?(?:task\s+to|task|to|)\s*(.+?)(?:\.|$)',
                r'(?:add|create|make)\s+(.+?)(?:\.|$)'
            ]

            task_title = None
            for pattern in patterns:
                match = re.search(pattern, user_message_lower := user_message.lower())
                if match:
                    task_title = match.group(1).strip()
                    break

            # If we couldn't extract it with regex, use the remainder after the first verb
            if not task_title:
                parts = user_message.split()
                for i, part in enumerate(parts):
                    if part.lower() in ["add", "create", "make"]:
                        if i + 1 < len(parts):
                            task_title = " ".join(parts[i+1:])
                            break

            if not task_title:
                task_title = " ".join(user_message.split()[1:])  # Use remaining words as title

            # Remove common filler words
            task_title = task_title.replace("a ", "").replace("an ", "").replace("the ", "").strip()

            if not task_title:
                return "I couldn't determine what task to add. Please be more specific, like 'add buy groceries'."

            result = add_task(self.db_session, user_id, task_title)
            if result["success"]:
                return f"Successfully added task '{result['title']}' with ID {result['task_id']}."
            else:
                return f"Failed to add task: {str(result)}"

        except Exception as e:
            return f"Error adding task: {str(e)}"

    def _handle_list_tasks_intent(self, user_message: str, user_id: str) -> str:
        """Handle list tasks intent"""
        try:
            # Check if user wants to filter by status
            status_filter = None
            if "completed" in user_message_lower := user_message.lower():
                status_filter = "completed"
            elif "pending" in user_message_lower or "incomplete" in user_message_lower:
                status_filter = "pending"

            result = list_tasks(self.db_session, user_id, status=status_filter)
            tasks = result["tasks"]

            if not tasks:
                status_text = f" that are {status_filter}" if status_filter else ""
                return f"You don't have any tasks{status_text}."

            # Format the response
            status_text = f" that are {status_filter}" if status_filter else ""
            response = f"Here are your tasks{status_text}:\n"
            for task in tasks:
                response += f"- [{task['task_id'][:8]}...] {task['title']} ({task['status']})\n"

            return response.strip()

        except Exception as e:
            return f"Error listing tasks: {str(e)}"

    def _handle_complete_task_intent(self, user_message: str, user_id: str) -> str:
        """Handle complete task intent"""
        try:
            # Extract task ID or title
            task_identifier = None
            user_message_lower = user_message.lower()

            # Look for patterns like "complete task [id]" or "mark [title] as complete"
            import re
            patterns = [
                r'(?:complete|done|finish|completed)\s+(?:task\s+)?(#?\w+)',
                r'(?:complete|done|finish|completed)\s+(.+?)(?:\s+(?:as\s+|is\s+)?(?:complete|done|finished))?',
                r'mark\s+(.+?)\s+(?:as\s+|is\s+)?(?:complete|done|finished)'
            ]

            for pattern in patterns:
                match = re.search(pattern, user_message_lower)
                if match:
                    task_identifier = match.group(1).strip().replace("#", "")
                    break

            # If no identifier extracted, try to get it differently
            if not task_identifier:
                # Look for anything that looks like an ID in the message
                words = user_message.split()
                for word in words:
                    # Simple check - if it looks like a partial UUID
                    if len(word) >= 8 and any(c.isalnum() for c in word):
                        task_identifier = word
                        break

            if not task_identifier:
                return "Please specify which task to complete. Example: 'complete task ABC123' or 'mark buy groceries as complete'."

            # If it's not a full UUID, we might need to find it by title
            if len(task_identifier) < 32:  # Not a full UUID
                # Try to find by title among user's tasks
                tasks_result = list_tasks(self.db_session, user_id)
                matching_task = None
                for task in tasks_result["tasks"]:
                    if task_identifier.lower() in task["title"].lower():
                        task_identifier = task["task_id"]
                        break

                if not matching_task and tasks_result["tasks"]:
                    # If not found by partial title, use the first task as a guess (with warning)
                    return f"Could not find a task matching '{task_identifier}'. Here are your tasks: {[t['title'] for t in tasks_result['tasks']]}"

            result = complete_task(self.db_session, user_id, task_identifier)
            if result["success"]:
                return f"Successfully marked task '{result['title']}' as {result['status']}."
            else:
                return f"Failed to complete task: {str(result)}"

        except Exception as e:
            return f"Error completing task: {str(e)}"

    def _handle_update_task_intent(self, user_message: str, user_id: str) -> str:
        """Handle update task intent"""
        try:
            # For simplicity, assume format like "update task [id] to [new title]"
            import re
            pattern = r'(?:update|change|modify|edit)\s+(?:task\s+)?(\w+)\s+to\s+(.+)$'
            match = re.search(pattern, user_message, re.IGNORECASE)

            if not match:
                return "Please specify the task to update in the format 'update task [ID] to [new title]'."

            task_id, new_title = match.groups()
            task_id = task_id.replace("#", "")  # Remove hash if present

            result = update_task(self.db_session, user_id, task_id, title=new_title)
            if result["success"]:
                return f"Successfully updated task '{result['title']}' (ID: {result['task_id'][:8]}...)."
            else:
                return f"Failed to update task: {str(result)}"

        except Exception as e:
            return f"Error updating task: {str(e)}"

    def _handle_delete_task_intent(self, user_message: str, user_id: str) -> str:
        """Handle delete task intent"""
        try:
            # Extract task ID
            import re
            pattern = r'(?:delete|remove)\s+(?:task\s+)?(\w+)'
            match = re.search(pattern, user_message, re.IGNORECASE)

            if not match:
                return "Please specify which task to delete. Example: 'delete task ABC123'."

            task_id = match.group(1).replace("#", "")  # Remove hash if present

            result = delete_task(self.db_session, user_id, task_id)
            if result["success"]:
                return f"Successfully deleted task (ID: {task_id[:8]}...)."
            else:
                return f"Failed to delete task: {str(result)}"

        except Exception as e:
            return f"Error deleting task: {str(e)}"
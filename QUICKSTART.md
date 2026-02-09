# Phase III: AI-Powered Todo Chatbot - Quick Start Guide

## ✅ Setup Complete!

Your Phase III implementation is now running locally.

## 🚀 Services Running

- **Backend API**: http://localhost:8001
- **Frontend**: http://localhost:3000 (starting in separate window)

## 📝 How to Test the Chatbot

### Step 1: Register a User

Open a new terminal and run:

```bash
curl -X POST http://localhost:8001/auth/register \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"test@example.com\", \"password\": \"testpass123\"}"
```

### Step 2: Login to Get JWT Token

```bash
curl -X POST http://localhost:8001/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"test@example.com\", \"password\": \"testpass123\"}"
```

**Save the `access_token` from the response!**

### Step 3: Test Chat Endpoint

Replace `YOUR_USER_ID` and `YOUR_TOKEN` with values from login response:

```bash
curl -X POST http://localhost:8001/api/YOUR_USER_ID/chat \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"Add a task to buy groceries\"}"
```

### Step 4: Use the Web Interface

1. Open browser to http://localhost:3000
2. Login with your credentials
3. Navigate to the chat page
4. Start chatting with the AI assistant!

## 💬 Example Chat Commands

Try these natural language commands:

- "Add a task to buy groceries"
- "Show me all my tasks"
- "List my pending tasks"
- "Mark task [ID] as complete"
- "Update task [ID] to buy milk instead"
- "Delete task [ID]"

## 🔧 Troubleshooting

### Backend not responding?
```bash
# Check if backend is running
curl http://localhost:8001/health

# If not, restart:
cd backend
python main.py
```

### Frontend not loading?
```bash
# Check if frontend is running
# Open http://localhost:3000 in browser

# If not, restart:
cd frontend
npm start
```

### Database connection issues?
- Verify your `.env` file has correct DATABASE_URL
- Check Neon DB is accessible
- Run: `python -c "from src.database import create_db_and_tables; create_db_and_tables()"`

### OpenAI API errors?
- Verify OPENAI_API_KEY in `.env` is correct
- Check OpenAI API quota and billing
- Test: `curl https://api.openai.com/v1/models -H "Authorization: Bearer YOUR_KEY"`

## 📊 API Endpoints

- `GET /health` - Health check
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT
- `POST /api/{user_id}/chat` - Send message to chatbot
- `GET /tasks/{user_id}` - List tasks
- `POST /tasks/{user_id}` - Create task

## 🎯 What's Working

✅ Backend API with OpenAI integration
✅ Database with conversation persistence
✅ JWT authentication
✅ All 5 MCP tools (add, list, complete, update, delete tasks)
✅ Natural language understanding
✅ Chat UI with loading states and error handling

## 📁 Key Files

- `backend/main.py` - Backend entry point
- `backend/src/services/openai_chat_service.py` - AI agent
- `backend/src/api/chat_routes.py` - Chat endpoint
- `frontend/src/components/ChatInterface.jsx` - Chat UI
- `backend/.env` - Backend configuration
- `frontend/.env` - Frontend configuration

## 🔐 Security Notes

- JWT tokens expire after 30 minutes
- All chat endpoints require authentication
- Per-user data isolation enforced
- Passwords are hashed with bcrypt

## 🎉 Success!

Your Phase III AI-powered todo chatbot is ready to use. The system uses OpenAI GPT-3.5-turbo for natural language understanding and can handle complex task management commands through conversation.

Enjoy your AI-powered task manager! 🚀

#!/bin/bash
# Test script for Phase III AI Chatbot

echo "==================================="
echo "Phase III AI Chatbot - Test Script"
echo "==================================="
echo ""

# Test 1: Health Check
echo "1. Testing Backend Health..."
curl -s http://localhost:8001/health | python -m json.tool
echo ""

# Test 2: Register User
echo "2. Registering test user..."
REGISTER_RESPONSE=$(curl -s -X POST http://localhost:8001/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "testuser@example.com", "password": "testpass123"}')
echo $REGISTER_RESPONSE | python -m json.tool
echo ""

# Test 3: Login
echo "3. Logging in..."
LOGIN_RESPONSE=$(curl -s -X POST http://localhost:8001/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "testuser@example.com", "password": "testpass123"}')
echo $LOGIN_RESPONSE | python -m json.tool

# Extract token and user_id
TOKEN=$(echo $LOGIN_RESPONSE | python -c "import sys, json; print(json.load(sys.stdin)['access_token'])" 2>/dev/null)
USER_ID=$(echo $LOGIN_RESPONSE | python -c "import sys, json; print(json.load(sys.stdin)['user']['id'])" 2>/dev/null)

if [ -z "$TOKEN" ]; then
    echo "Login failed or user already exists. Try with existing credentials."
    exit 1
fi

echo ""
echo "Token: ${TOKEN:0:20}..."
echo "User ID: $USER_ID"
echo ""

# Test 4: Chat - Add Task
echo "4. Testing Chat - Add Task..."
curl -s -X POST "http://localhost:8001/api/$USER_ID/chat" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Add a task to buy groceries"}' | python -m json.tool
echo ""

# Test 5: Chat - List Tasks
echo "5. Testing Chat - List Tasks..."
curl -s -X POST "http://localhost:8001/api/$USER_ID/chat" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Show me all my tasks"}' | python -m json.tool
echo ""

echo "==================================="
echo "✅ All tests completed!"
echo "==================================="
echo ""
echo "Next steps:"
echo "1. Open http://localhost:3000 in your browser"
echo "2. Login with: testuser@example.com / testpass123"
echo "3. Navigate to the chat page"
echo "4. Start chatting with your AI assistant!"

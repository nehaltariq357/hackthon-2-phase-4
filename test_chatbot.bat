@echo off
REM Test script for Phase III AI Chatbot (Windows)

echo ===================================
echo Phase III AI Chatbot - Test Script
echo ===================================
echo.

REM Test 1: Health Check
echo 1. Testing Backend Health...
curl -s http://localhost:8001/health
echo.
echo.

REM Test 2: Register User
echo 2. Registering test user...
curl -s -X POST http://localhost:8001/auth/register -H "Content-Type: application/json" -d "{\"email\": \"testuser@example.com\", \"password\": \"testpass123\"}"
echo.
echo.

REM Test 3: Login
echo 3. Logging in...
curl -s -X POST http://localhost:8001/auth/login -H "Content-Type: application/json" -d "{\"email\": \"testuser@example.com\", \"password\": \"testpass123\"}" > login_response.json
type login_response.json
echo.
echo.

echo ===================================
echo Manual Testing Instructions:
echo ===================================
echo.
echo 1. Copy the "access_token" from login_response.json
echo 2. Copy the "id" from the user object
echo 3. Test chat endpoint:
echo.
echo    curl -X POST "http://localhost:8001/api/YOUR_USER_ID/chat" ^
echo      -H "Authorization: Bearer YOUR_TOKEN" ^
echo      -H "Content-Type: application/json" ^
echo      -d "{\"message\": \"Add a task to buy groceries\"}"
echo.
echo 4. Open http://localhost:3000 in your browser
echo 5. Login and navigate to /chat
echo.

pause

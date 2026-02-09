# Chat Endpoint API Specification

## Endpoint Details

### POST /api/{user_id}/chat

**Description**: Main chat endpoint for sending messages to the chatbot and receiving responses

**Path Parameters**:
- `user_id` (string): Unique identifier for the requesting user (UUID format)

**Headers**:
- `Authorization`: Bearer token with valid JWT (required)
- `Content-Type`: application/json (required)

**Request Body**:
```json
{
  "message": "User's natural language message",
  "conversation_id": "Optional conversation identifier",
  "timestamp": "ISO 8601 timestamp of message"
}
```

**Response Schema**:
```json
{
  "response": "Bot's natural language response",
  "conversation_id": "Identifier for the conversation thread",
  "tool_calls": [
    {
      "tool_name": "Name of MCP tool called",
      "parameters": {},
      "result": "Result of the tool call"
    }
  ],
  "status": "success | error",
  "timestamp": "ISO 8601 timestamp of response"
}
```

**Error Responses**:
- `401 Unauthorized`: Invalid or expired JWT token
- `403 Forbidden`: User attempting to access another user's conversations
- `400 Bad Request`: Malformed request body
- `500 Internal Server Error`: System failure during processing

## JWT Enforcement

- **Token Validation**: All requests must include a valid JWT in Authorization header
- **User Verification**: JWT claims must match the user_id in the path parameter
- **Token Expiration**: System rejects expired tokens with 401 response
- **Signature Verification**: JWT signature must be valid and match issuer
- **Claim Validation**: Token must contain required claims (user_id, exp, iss)
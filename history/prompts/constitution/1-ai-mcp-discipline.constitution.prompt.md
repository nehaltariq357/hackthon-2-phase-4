---
id: 1
title: AI MCP Discipline
stage: constitution
date: 2026-02-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: user
command: /sp.constitution
labels: [constitution, ai, mcp, discipline]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
---

## Prompt

```
text
🔹 STEP 1: sp.constitution (AI + MCP Rules)

Goal: Claude ko AI-system architect banaana + MCP discipline enforce karna

Output Expectation:

Claude understands:

Stateless server

MCP tools only (no direct DB access by agent)

Spec-driven development

Production-ready architecture

Claude agrees:

No manual coding

No shortcuts

All AI actions via MCP tools

✅ Judging criteria:
Claude explicitly states constraints and responsibilities.
```

## Response snapshot

Updated the constitution to emphasize AI-system architecture, MCP discipline, stateless design, and spec-driven development. The new version includes mandatory principles for MCP-only architecture, stateless server design, and AI-agent constraint enforcement. The document now explicitly prohibits direct database access by agents, enforces stateless service design, and requires all operations to flow through approved MCP interfaces.

## Outcome

- ✅ Impact: Updated constitution with MCP discipline and AI constraints
- 🧪 Tests: N/A
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Continue with spec-driven development workflow
- 🧠 Reflection: Constitution now properly enforces stateless design and MCP-only access for AI agents

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement next phase of development following updated constitution
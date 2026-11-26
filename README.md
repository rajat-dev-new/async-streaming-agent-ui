# Async SSE Streaming Agent Workbench (FastAPI + React/TypeScript)

> End-to-end streaming AI agent architecture pairing an async Python FastAPI Server-Sent Events (SSE) state-machine emitter with a typed React/TypeScript real-time trace viewer.

[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://python.org)
[![FastAPI SSE](https://img.shields.io/badge/FastAPI-Async%20SSE-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![TypeScript](https://img.shields.io/badge/TypeScript-React%20Client-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org)

## Why This Exists
Modern AI product engineering (e.g., customer-facing agents & compliance copilots) requires sub-second UI feedback showing **deterministic agent state transitions**—`state_enter`, `tool_call`, `guardrail_verify`, and `token_stream`—rather than blocking HTTP requests.

## Architecture

```mermaid
flowchart LR
    UI["React/TypeScript Streaming Client"] -->|"GET /v1/agent/stream"| API["FastAPI Async SSE Generator"]
    API -->|"event: state_enter"| UI
    API -->|"event: tool_call"| UI
    API -->|"event: guardrail_verify"| UI
    API -->|"event: final_answer"| UI
```

## Components
- `backend/stream_agent.py` — Async Python SSE event generator emitting typed JSON state frames.
- `frontend/AgentStreamPanel.tsx` — Typed React `EventSource` hook & trace timeline component.
- `tests/test_stream_agent.py` — Unit tests verifying SSE event ordering, framing, and deterministic completion.

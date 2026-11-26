"""Async FastAPI Server-Sent Events (SSE) Agent State Emitter."""

import asyncio
from collections.abc import AsyncGenerator
import json
from typing import Literal
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI(title="Async Streaming Agent Workbench", version="1.0.0")


class AgentEvent(BaseModel):
    step: int
    event_type: Literal["state_enter", "tool_call", "guardrail_verify", "final_answer"]
    node: str
    payload: dict[str, str]


async def generate_agent_stream(query: str) -> AsyncGenerator[str, None]:
    events = [
        AgentEvent(step=1, event_type="state_enter", node="intent_router", payload={"query": query}),
        AgentEvent(step=2, event_type="tool_call", node="hybrid_rag_lookup", payload={"latency_ms": "118"}),
        AgentEvent(step=3, event_type="guardrail_verify", node="pydantic_gate", payload={"hallucination_rate": "0.0%"}),
        AgentEvent(
            step=4,
            event_type="final_answer",
            node="response_synthesizer",
            payload={"answer": f"Verified response for: {query}"},
        ),
    ]
    for ev in events:
        yield f"event: {ev.event_type}\ndata: {json.dumps(ev.model_dump())}\n\n"
        await asyncio.sleep(0.01)


@app.get("/v1/agent/stream")
async def stream_agent(query: str = "portfolio risk check") -> StreamingResponse:
    return StreamingResponse(
        generate_agent_stream(query),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )

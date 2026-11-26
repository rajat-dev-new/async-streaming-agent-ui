from fastapi.testclient import TestClient
from backend.stream_agent import app

client = TestClient(app)


def test_sse_stream_emits_ordered_agent_lifecycle() -> None:
    with client.stream("GET", "/v1/agent/stream?query=capital+adequacy") as resp:
        assert resp.status_code == 200
        assert "text/event-stream" in resp.headers["content-type"]
        body = "".join(resp.iter_text())

    assert "event: state_enter" in body
    assert "event: tool_call" in body
    assert "event: guardrail_verify" in body
    assert "event: final_answer" in body
    assert "capital adequacy" in body

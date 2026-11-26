import React, { useEffect, useState } from "react";

export interface AgentEvent {
  step: number;
  event_type: "state_enter" | "tool_call" | "guardrail_verify" | "final_answer";
  node: string;
  payload: Record<string, string>;
}

export function AgentStreamPanel({ query }: { query: string }) {
  const [events, setEvents] = useState<AgentEvent[]>([]);
  const [status, setStatus] = useState<"idle" | "streaming" | "done">("idle");

  useEffect(() => {
    setEvents([]);
    setStatus("streaming");

    const source = new EventSource(`/v1/agent/stream?query=${encodeURIComponent(query)}`);
    const eventTypes: AgentEvent["event_type"][] = [
      "state_enter",
      "tool_call",
      "guardrail_verify",
      "final_answer",
    ];

    eventTypes.forEach((type) => {
      source.addEventListener(type, (e: MessageEvent) => {
        const parsed: AgentEvent = JSON.parse(e.data);
        setEvents((prev) => [...prev, parsed]);
        if (type === "final_answer") {
          setStatus("done");
          source.close();
        }
      });
    });

    source.onerror = () => {
      setStatus("done");
      source.close();
    };

    return () => source.close();
  }, [query]);

  return (
    <div className="agent-stream-panel" data-status={status}>
      <h4>Agent Execution Trace ({status})</h4>
      <ul>
        {events.map((ev) => (
          <li key={ev.step}>
            <strong>[{ev.event_type}]</strong> {ev.node} — {JSON.stringify(ev.payload)}
          </li>
        ))}
      </ul>
    </div>
  );
}

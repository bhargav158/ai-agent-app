import { useEffect, useRef } from "react";

const TOOL_ICONS = {
  web_search: "🔍",
  save_note: "📝",
  read_notes: "📖",
  summarize_text: "✂️",
  create_task_list: "📋",
  get_current_time: "🕐",
};

function EventItem({ event }) {
  if (event.type === "start") {
    return (
      <div className="event event-start">
        <span className="event-icon">🚀</span>
        <div className="event-content">
          <div className="event-type">AGENT STARTED</div>
          <div className="event-body">Goal: {event.goal}</div>
        </div>
      </div>
    );
  }

  if (event.type === "thinking") {
    return (
      <div className="event event-thinking">
        <span className="event-icon spin">⚙️</span>
        <div className="event-content">
          <div className="event-type">PROCESSING</div>
          <div className="event-body muted">{event.message}</div>
        </div>
      </div>
    );
  }

  if (event.type === "thought") {
    return (
      <div className="event event-thought">
        <span className="event-icon">💭</span>
        <div className="event-content">
          <div className="event-type">THOUGHT · Iteration {event.iteration}</div>
          <div className="event-body">{event.message}</div>
        </div>
      </div>
    );
  }

  if (event.type === "tool_call") {
    return (
      <div className="event event-tool-call">
        <span className="event-icon">{TOOL_ICONS[event.tool] || "⚙️"}</span>
        <div className="event-content">
          <div className="event-type">
            TOOL CALL · <span className="tool-name-highlight">{event.tool}</span>
            <span className="task-badge">#{event.task_id}</span>
          </div>
          <div className="event-body code-block">
            {JSON.stringify(event.input, null, 2)}
          </div>
        </div>
      </div>
    );
  }

  if (event.type === "tool_result") {
    return (
      <div className="event event-tool-result">
        <span className="event-icon">✅</span>
        <div className="event-content">
          <div className="event-type">
            RESULT · <span className="tool-name-highlight">{event.tool}</span>
            <span className="task-badge">#{event.task_id}</span>
          </div>
          <div className="event-body result-block">{event.result}</div>
        </div>
      </div>
    );
  }

  if (event.type === "error") {
    return (
      <div className="event event-error">
        <span className="event-icon">❌</span>
        <div className="event-content">
          <div className="event-type">ERROR</div>
          <div className="event-body">{event.message}</div>
        </div>
      </div>
    );
  }

  return null;
}

export default function EventFeed({ events, summary, status }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [events, summary]);

  return (
    <div className="event-feed-card">
      <div className="card-label">
        LIVE EXECUTION FEED
        {status === "running" && (
          <span className="live-badge">● LIVE</span>
        )}
      </div>

      <div className="event-feed-scroll">
        {events.length === 0 && status === "idle" && (
          <div className="feed-empty">
            <div className="feed-empty-icon">⬡</div>
            <div>Agent feed will appear here once deployed</div>
          </div>
        )}

        {events.map((event, i) => (
          <EventItem key={i} event={event} />
        ))}

        {summary && (
          <div className="event event-summary">
            <span className="event-icon">🎯</span>
            <div className="event-content">
              <div className="event-type">MISSION COMPLETE · FINAL SUMMARY</div>
              <div className="event-body summary-body">{summary}</div>
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>
    </div>
  );
}

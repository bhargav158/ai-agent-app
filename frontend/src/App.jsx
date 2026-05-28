import { useState, useRef, useCallback } from "react";
import AgentDashboard from "./components/AgentDashboard";
import GoalInput from "./components/GoalInput";
import EventFeed from "./components/EventFeed";
import "./App.css";

export default function App() {
  const [events, setEvents] = useState([]);
  const [status, setStatus] = useState("idle"); // idle | running | done | error
  const [goal, setGoal] = useState("");
  const [summary, setSummary] = useState("");
  const wsRef = useRef(null);

  const runAgent = useCallback((goalText) => {
    if (wsRef.current) wsRef.current.close();
    setEvents([]);
    setSummary("");
    setGoal(goalText);
    setStatus("running");

    const ws = new WebSocket("ws://localhost:8000/ws/agent");
    wsRef.current = ws;

    ws.onopen = () => {
      ws.send(JSON.stringify({ goal: goalText }));
    };

    ws.onmessage = (msg) => {
      const event = JSON.parse(msg.data);
      if (event.type === "done") {
        setSummary(event.summary);
        setStatus("done");
      } else if (event.type === "error") {
        setStatus("error");
        setEvents((prev) => [...prev, event]);
      } else {
        setEvents((prev) => [...prev, event]);
      }
    };

    ws.onerror = () => setStatus("error");
    ws.onclose = () => {
      if (status === "running") setStatus("idle");
    };
  }, [status]);

  const reset = () => {
    if (wsRef.current) wsRef.current.close();
    setEvents([]);
    setSummary("");
    setGoal("");
    setStatus("idle");
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-left">
          <div className="logo">
            <span className="logo-icon">⬡</span>
            <span className="logo-text">AGENT<span className="logo-accent">OS</span></span>
          </div>
          <span className="tagline">Autonomous Task Execution</span>
        </div>
        <div className="header-right">
          <span className={`status-badge status-${status}`}>
            {status === "running" && <span className="pulse-dot" />}
            {status.toUpperCase()}
          </span>
        </div>
      </header>

      <main className="app-main">
        <div className="left-panel">
          <GoalInput onSubmit={runAgent} onReset={reset} status={status} />
          <AgentDashboard events={events} status={status} goal={goal} />
        </div>
        <div className="right-panel">
          <EventFeed events={events} summary={summary} status={status} />
        </div>
      </main>
    </div>
  );
}

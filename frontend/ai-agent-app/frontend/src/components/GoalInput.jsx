import { useState } from "react";

const EXAMPLE_GOALS = [
  "Research the top 5 AI agent frameworks and summarize their pros and cons",
  "Create a productivity plan for learning React in 30 days",
  "Analyze the latest trends in full-stack development and save key findings",
  "Plan a project roadmap for building a SaaS product from scratch",
];

export default function GoalInput({ onSubmit, onReset, status }) {
  const [value, setValue] = useState("");
  const isRunning = status === "running";

  const handleSubmit = () => {
    if (value.trim() && !isRunning) onSubmit(value.trim());
  };

  const handleExample = (goal) => {
    setValue(goal);
  };

  return (
    <div className="goal-input-card">
      <div className="card-label">MISSION OBJECTIVE</div>
      <textarea
        className="goal-textarea"
        placeholder="Enter a high-level goal for the agent to execute..."
        value={value}
        onChange={(e) => setValue(e.target.value)}
        disabled={isRunning}
        rows={3}
        onKeyDown={(e) => {
          if (e.key === "Enter" && e.metaKey) handleSubmit();
        }}
      />
      <div className="goal-actions">
        <button
          className="btn-primary"
          onClick={handleSubmit}
          disabled={!value.trim() || isRunning}
        >
          {isRunning ? (
            <>
              <span className="spinner" /> EXECUTING...
            </>
          ) : (
            "▶ DEPLOY AGENT"
          )}
        </button>
        {status !== "idle" && (
          <button className="btn-secondary" onClick={onReset}>
            ↺ RESET
          </button>
        )}
      </div>

      <div className="examples-section">
        <div className="examples-label">QUICK EXAMPLES</div>
        <div className="examples-list">
          {EXAMPLE_GOALS.map((goal, i) => (
            <button
              key={i}
              className="example-chip"
              onClick={() => handleExample(goal)}
              disabled={isRunning}
            >
              {goal}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}

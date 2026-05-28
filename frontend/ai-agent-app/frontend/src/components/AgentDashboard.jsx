export default function AgentDashboard({ events, status, goal }) {
  const toolCalls = events.filter((e) => e.type === "tool_call");
  const thoughts = events.filter((e) => e.type === "thought");
  const toolResults = events.filter((e) => e.type === "tool_result");

  const toolCounts = toolCalls.reduce((acc, e) => {
    acc[e.tool] = (acc[e.tool] || 0) + 1;
    return acc;
  }, {});

  const TOOL_ICONS = {
    web_search: "🔍",
    save_note: "📝",
    read_notes: "📖",
    summarize_text: "✂️",
    create_task_list: "📋",
    get_current_time: "🕐",
  };

  return (
    <div className="dashboard-card">
      <div className="card-label">AGENT METRICS</div>

      <div className="metrics-grid">
        <div className="metric">
          <div className="metric-value">{thoughts.length}</div>
          <div className="metric-label">Thoughts</div>
        </div>
        <div className="metric">
          <div className="metric-value">{toolCalls.length}</div>
          <div className="metric-label">Tool Calls</div>
        </div>
        <div className="metric">
          <div className="metric-value">{toolResults.length}</div>
          <div className="metric-label">Results</div>
        </div>
        <div className="metric">
          <div className={`metric-value status-color-${status}`}>
            {status === "running" ? "●" : status === "done" ? "✓" : "○"}
          </div>
          <div className="metric-label">Status</div>
        </div>
      </div>

      {Object.keys(toolCounts).length > 0 && (
        <div className="tool-usage">
          <div className="tool-usage-label">TOOLS USED</div>
          <div className="tool-chips">
            {Object.entries(toolCounts).map(([tool, count]) => (
              <div key={tool} className="tool-chip">
                <span>{TOOL_ICONS[tool] || "⚙️"}</span>
                <span className="tool-name">{tool.replace(/_/g, " ")}</span>
                <span className="tool-count">×{count}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {status === "idle" && (
        <div className="idle-hint">
          Deploy the agent to see live execution metrics
        </div>
      )}
    </div>
  );
}

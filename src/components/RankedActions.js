import React from 'react';

const RankedActions = ({ actions }) => {
  if (!actions || actions.length === 0) return null;

  const getPriorityColor = (rank) => {
    if (rank === 1) return '#ff6b6b'; // High priority - red
    if (rank === 2) return '#ffa500'; // Medium-high - orange
    if (rank === 3) return '#58B09C'; // Medium - ocean mist
    return '#4A442D'; // Lower priority - dark khaki
  };

  return (
    <div className="ranked-actions">
      <h3>ML-Prioritized Actions</h3>
      <p className="section-description">
        Actions ranked by priority based on your situation and risk profile
      </p>
      <div className="actions-list">
        {actions.map((action, index) => (
          <div
            key={action.action_id || index}
            className="action-item"
            style={{ borderLeftColor: getPriorityColor(action.rank) }}
          >
            <div className="action-rank">
              <span className="rank-number">{action.rank}</span>
              <span className="priority-badge" style={{ backgroundColor: getPriorityColor(action.rank) }}>
                Priority {action.rank}
              </span>
            </div>
            <div className="action-content">
              <h4>{action.action_name}</h4>
              <p className="action-score">
                Priority Score: {(action.priority_score * 100).toFixed(1)}%
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default RankedActions;


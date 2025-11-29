import React from 'react';

const RiskScore = ({ riskScore }) => {
  if (riskScore === undefined || riskScore === null) return null;

  const getRiskLevel = (score) => {
    if (score < 0.33) return { level: 'Low', color: '#58B09C' };
    if (score < 0.67) return { level: 'Medium', color: '#ffa500' };
    return { level: 'High', color: '#ff6b6b' };
  };

  const risk = getRiskLevel(riskScore);
  const percentage = Math.round(riskScore * 100);

  return (
    <div className="risk-score-display">
      <h3>Predicted Risk Score</h3>
      <div className="risk-score-content">
        <div className="risk-score-circle" style={{ borderColor: risk.color }}>
          <span className="risk-score-value" style={{ color: risk.color }}>
            {percentage}%
          </span>
        </div>
        <div className="risk-score-info">
          <p className="risk-level" style={{ color: risk.color }}>
            {risk.level} Risk
          </p>
          <p className="risk-description">
            Based on hazard type, severity, and your context
          </p>
        </div>
      </div>
      <div className="risk-bar">
        <div
          className="risk-bar-fill"
          style={{
            width: `${percentage}%`,
            backgroundColor: risk.color
          }}
        />
      </div>
    </div>
  );
};

export default RiskScore;


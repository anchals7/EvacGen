import React from 'react';

const ClusterDisplay = ({ cluster }) => {
  if (!cluster) return null;

  const clusterColors = {
    0: '#ff6b6b', // Red - Low Preparedness
    1: '#58B09C', // Ocean Mist - Moderate
    2: '#386150'  // Hunter Green - High Preparedness
  };

  const clusterIcons = {
    0: '⚠️',
    1: '⚡',
    2: '✅'
  };

  const color = clusterColors[cluster.cluster_id] || '#4A442D';
  const icon = clusterIcons[cluster.cluster_id] || '📊';

  return (
    <div className="cluster-display" style={{ borderColor: color }}>
      <div className="cluster-header">
        <span className="cluster-icon" style={{ color }}>{icon}</span>
        <div className="cluster-info">
          <h3>{cluster.cluster_label}</h3>
          <p className="cluster-description">{cluster.description}</p>
        </div>
      </div>
      <div className="cluster-badge" style={{ backgroundColor: color }}>
        {cluster.cluster_label}
      </div>
    </div>
  );
};

export default ClusterDisplay;


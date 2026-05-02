// src/components/DailyOverview.jsx
import React from 'react';
import ProgressRing from './ProgressRing';
import './DailyOverview.css';

const DailyOverview = ({ overallProgress = 0, lastUpdated = null }) => {
  const formatTime = (dateString) => {
    if (!dateString) return 'Not updated today';
    const date = new Date(dateString);
    return date.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' });
  };

  return (
    <div className="daily-overview">
      <div className="overview-header">
        <h2>Today's Progress</h2>
        <div className="last-updated">
          Updated: {formatTime(lastUpdated)}
        </div>
      </div>
      
      <div className="overview-content">
        <ProgressRing progress={overallProgress} size={200} />
        <div className="overview-stats">
          <div className="stat-item">
            <span className="stat-emoji">🎯</span>
            <span className="stat-text">Daily Target</span>
            <span className="stat-value">100%</span>
          </div>
          <div className="stat-item">
            <span className="stat-emoji">✅</span>
            <span className="stat-text">Completed</span>
            <span className="stat-value">{overallProgress}%</span>
          </div>
          <div className="stat-item">
            <span className="stat-emoji">⏳</span>
            <span className="stat-text">Remaining</span>
            <span className="stat-value">{100 - overallProgress}%</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default DailyOverview;

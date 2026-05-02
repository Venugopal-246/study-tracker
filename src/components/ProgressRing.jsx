// src/components/ProgressRing.jsx
import React, { useEffect, useRef } from 'react';
import './ProgressRing.css';

const ProgressRing = ({ progress = 0, size = 200 }) => {
  const circleRef = useRef(null);
  const circumference = 2 * Math.PI * 45; // radius = 45 for viewBox="0 0 100 100"

  useEffect(() => {
    if (circleRef.current) {
      const offset = circumference - (progress / 100) * circumference;
      circleRef.current.style.strokeDashoffset = offset;
    }
  }, [progress, circumference]);

  return (
    <div className="progress-ring-container" style={{ width: size, height: size }}>
      <svg className="progress-ring" viewBox="0 0 100 100">
        <circle 
          className="progress-ring-bg" 
          cx="50" 
          cy="50" 
          r="45"
        ></circle>
        <circle 
          ref={circleRef}
          className="progress-ring-fg" 
          cx="50" 
          cy="50" 
          r="45"
        ></circle>
      </svg>
      <div className="progress-text">
        <span className="percentage">{Math.round(progress)}%</span>
        <span className="label">Complete</span>
      </div>
    </div>
  );
};

export default ProgressRing;

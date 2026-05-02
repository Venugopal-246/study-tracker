// src/components/SubjectCard.jsx
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { calculateProgress } from '../utils/helpers';
import './SubjectCard.css';

const SubjectCard = ({ subject, progress = {} }) => {
  const navigate = useNavigate();
  
  const handleClick = () => {
    navigate(`/subject/${subject.id}`);
  };

  const renderGoals = () => {
    return subject.goals.map(goal => {
      const completed = progress[goal.id]?.completed || 0;
      const progressPercent = calculateProgress(completed, goal.target);
      
      return (
        <div key={goal.id} className="goal-item">
          <div className="goal-info">
            <span className="goal-name">{goal.name}</span>
            <span className="goal-count">{completed}/{goal.target}</span>
          </div>
          <div className="progress-bar">
            <div 
              className="progress-fill" 
              style={{ width: `${progressPercent}%` }}
            ></div>
          </div>
        </div>
      );
    });
  };

  const totalProgress = subject.goals.length > 0 
    ? Math.round(
        subject.goals.reduce((sum, goal) => {
          const completed = progress[goal.id]?.completed || 0;
          return sum + calculateProgress(completed, goal.target);
        }, 0) / subject.goals.length
      )
    : 0;

  return (
    <div 
      className="subject-card"
      onClick={handleClick}
      style={{ borderTopColor: subject.color }}
    >
      <div className="card-header">
        <div className="subject-title">
          <span className="emoji">{subject.emoji}</span>
          <h3>{subject.name}</h3>
        </div>
        <div className="completion-badge">
          {totalProgress}%
        </div>
      </div>

      <div className="card-body">
        <div className="goals-list">
          {renderGoals()}
        </div>
      </div>

      <button className="card-button">
        View Details →
      </button>
    </div>
  );
};

export default SubjectCard;

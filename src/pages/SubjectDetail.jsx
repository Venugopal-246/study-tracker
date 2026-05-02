// src/pages/SubjectDetail.jsx
import React, { useState, useEffect, useCallback } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { progressAPI, subjectsAPI } from '../services/api';
import { buildProgressByGoal, calculateProgress, normalizeSubject } from '../utils/helpers';
import './SubjectDetail.css';

const SubjectDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [subject, setSubject] = useState(null);
  const [progress, setProgress] = useState({});
  const [updateForm, setUpdateForm] = useState({});
  const [history, setHistory] = useState([]);

  const loadSubjectData = useCallback(async () => {
    try {
      const [subjectResponse, progressResponse, historyResponse] = await Promise.all([
        subjectsAPI.getById(id),
        progressAPI.getByDate(id),
        progressAPI.getHistory(id, 10)
      ]);

      const normalizedSubject = normalizeSubject(subjectResponse.data);
      const todayProgress = buildProgressByGoal(progressResponse.data);
      setSubject(normalizedSubject);
      setProgress(todayProgress);
      setHistory(historyResponse.data || []);

      const formData = {};
      normalizedSubject.goals.forEach((goal) => {
        formData[goal.id] = '';
      });
      setUpdateForm(formData);
    } catch (error) {
      console.error('Failed to load subject details:', error);
      navigate('/');
    }
  }, [id, navigate]);

  useEffect(() => {
    loadSubjectData();
  }, [loadSubjectData]);

  const handleInputChange = (goalId, value) => {
    setUpdateForm(prev => ({
      ...prev,
      [goalId]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    saveProgressUpdates();
  };

  const saveProgressUpdates = async () => {
    const updates = subject.goals
      .map((goal) => ({ goalId: Number(goal.id), increment: parseInt(updateForm[goal.id], 10) || 0 }))
      .filter((item) => item.increment > 0);

    if (updates.length === 0) {
      return;
    }

    const newProgress = { ...progress };
    for (const update of updates) {
      const currentCompleted = progress[String(update.goalId)]?.completed || 0;
      const completedCount = currentCompleted + update.increment;
      await progressAPI.update({
        subject_id: Number(id),
        goal_id: update.goalId,
        completed_count: completedCount
      });
      newProgress[String(update.goalId)] = { completed: completedCount };
    }

    setProgress(newProgress);
    await loadSubjectData();
  };

  if (!subject) {
    return <div>Loading subject...</div>;
  }

  const totalProgress = Math.round(
    subject.goals.reduce((sum, goal) => {
      const completed = progress[goal.id]?.completed || 0;
      return sum + calculateProgress(completed, goal.target);
    }, 0) / subject.goals.length
  );

  return (
    <div className="subject-detail">
      <div className="detail-header">
        <button className="back-btn" onClick={() => navigate('/')}>
          ← Back
        </button>
        <h1>{subject.emoji} {subject.name}</h1>
        <div className="detail-progress">{totalProgress}% Complete</div>
      </div>

      <div className="detail-content">
        <div className="goal-section">
          <h2>Today's Goals</h2>
          <div className="goals-breakdown">
            {subject.goals.map(goal => {
              const completed = progress[goal.id]?.completed || 0;
              const goalProgress = calculateProgress(completed, goal.target);
              const isCompleted = completed >= goal.target;

              return (
                <div key={goal.id} className={`goal-card ${isCompleted ? 'completed' : ''}`}>
                  <div className="goal-header">
                    <h3>{goal.name}</h3>
                    <span className="completion-status">
                      {isCompleted ? '✓' : `${completed}/${goal.target}`}
                    </span>
                  </div>
                  
                  <div className="goal-progress">
                    <div className="progress-bar">
                      <div 
                        className="progress-fill"
                        style={{ width: `${goalProgress}%` }}
                      ></div>
                    </div>
                    <span className="progress-text">{goalProgress}%</span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        <div className="update-section">
          <h2>Update Progress</h2>
          <form onSubmit={handleSubmit} className="update-form">
            {subject.goals.map(goal => (
              <div key={goal.id} className="form-group">
                <label>{goal.name}</label>
                <div className="input-group">
                  <input 
                    type="number" 
                    min="0"
                    placeholder={`Add ${goal.name.toLowerCase()}`}
                    value={updateForm[goal.id] || ''}
                    onChange={(e) => handleInputChange(goal.id, e.target.value)}
                  />
                  <span className="unit">{goal.target > 50 ? 'q' : 'item'}</span>
                </div>
              </div>
            ))}
            
            <button type="submit" className="btn-submit">
              ✓ Save Progress
            </button>
          </form>
        </div>

        <div className="history-section">
          <h2>Recent Updates</h2>
          <div className="history-list">
            {history.length > 0 ? (
              history.map((entry, idx) => (
                <div key={idx} className="history-item">
                  <div className="history-date">
                    {new Date(entry.date).toLocaleTimeString('en-US', {
                      hour: 'numeric',
                      minute: '2-digit',
                      second: '2-digit',
                      hour12: true
                    })}
                  </div>
                  <div className="history-updates">
                    {subject.goals.map(goal => {
                      const progressEntry = (entry.daily_progress_json || []).find(
                        (item) => Number(item.goal_id) === Number(goal.id)
                      );
                      const completed = progressEntry?.completed_count || 0;
                      return completed > 0 ? (
                        <span key={goal.id} className="update-badge">
                          {goal.name}: {completed}
                        </span>
                      ) : null;
                    })}
                  </div>
                </div>
              ))
            ) : (
              <p className="no-history">No updates yet today</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default SubjectDetail;

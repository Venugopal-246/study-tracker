// src/pages/Settings.jsx
import React, { useState } from 'react';
import { SUBJECTS } from '../utils/constants';
import './Settings.css';

const Settings = () => {
  const [goals, setGoals] = useState(SUBJECTS);
  const [theme, setTheme] = useState('light');
  const [saved, setSaved] = useState(false);

  const handleGoalChange = (subjectId, goalId, newTarget) => {
    setGoals(prevGoals =>
      prevGoals.map(subject =>
        subject.id === subjectId
          ? {
              ...subject,
              goals: subject.goals.map(goal =>
                goal.id === goalId
                  ? { ...goal, target: parseInt(newTarget) || 0 }
                  : goal
              )
            }
          : subject
      )
    );
  };

  const handleSaveGoals = () => {
    // Call API to save goals
    setSaved(true);
    setTimeout(() => setSaved(false), 3000);
  };

  const handleExportData = () => {
    const data = {
      subjects: goals,
      exportDate: new Date().toISOString()
    };
    const json = JSON.stringify(data, null, 2);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `study-tracker-backup-${new Date().toISOString().split('T')[0]}.json`;
    link.click();
    URL.revokeObjectURL(url);
  };

  const handleClearData = () => {
    if (window.confirm('Are you sure? This will delete all your data permanently!')) {
      // Call API to clear data
      alert('Data cleared!');
    }
  };

  return (
    <div className="settings">
      <h1>⚙️ Settings</h1>

      <div className="settings-container">
        <section className="settings-section">
          <h2>📚 Customize Daily Goals</h2>
          <p className="section-description">
            Adjust your daily targets for each subject
          </p>

          <div className="goals-editor">
            {goals.map(subject => (
              <div key={subject.id} className="subject-goals-group">
                <h3>{subject.emoji} {subject.name}</h3>
                <div className="goals-inputs">
                  {subject.goals.map(goal => (
                    <div key={goal.id} className="goal-input">
                      <label>{goal.name}</label>
                      <div className="input-wrapper">
                        <input
                          type="number"
                          min="0"
                          value={goal.target}
                          onChange={(e) =>
                            handleGoalChange(subject.id, goal.id, e.target.value)
                          }
                        />
                        <span className="unit">
                          {goal.type === 'questions' && 'q'}
                          {goal.type === 'words' && 'words'}
                          {goal.type === 'concepts' && 'item'}
                          {goal.type === 'topics' && 'item'}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>

          <button className="btn-save" onClick={handleSaveGoals}>
            ✓ Save Goals
          </button>
          {saved && <span className="saved-indicator">Goals saved!</span>}
        </section>

        <section className="settings-section">
          <h2>🎨 Theme Preference</h2>
          <div className="theme-options">
            <label className="theme-option">
              <input
                type="radio"
                name="theme"
                value="light"
                checked={theme === 'light'}
                onChange={(e) => setTheme(e.target.value)}
              />
              <span>☀️ Light Mode</span>
            </label>
            <label className="theme-option">
              <input
                type="radio"
                name="theme"
                value="dark"
                checked={theme === 'dark'}
                onChange={(e) => setTheme(e.target.value)}
              />
              <span>🌙 Dark Mode</span>
            </label>
          </div>
        </section>

        <section className="settings-section">
          <h2>💾 Data Management</h2>
          <div className="data-actions">
            <button className="btn-secondary" onClick={handleExportData}>
              📥 Export Data as JSON
            </button>
            <button className="btn-danger" onClick={handleClearData}>
              🗑️ Clear All Data
            </button>
          </div>
          <p className="section-description">
            Export your progress data for backup or import into another device
          </p>
        </section>

        <section className="settings-section">
          <h2>ℹ️ About</h2>
          <div className="about-content">
            <p><strong>Study Tracker v1.0.0</strong></p>
            <p>A personalized study progress tracker for managing daily learning goals across multiple subjects.</p>
            <p className="version-info">Built with React & Python</p>
          </div>
        </section>
      </div>
    </div>
  );
};

export default Settings;

import React, { useEffect, useState } from 'react';
import { progressAPI, statsAPI, subjectsAPI } from '../services/api';
import { buildProgressByGoal, calculateProgress, normalizeSubject } from '../utils/helpers';
import './Dashboard.css';

const subjectIcons = {
  Maths: 'SUM',
  English: 'A',
  Reasoning: 'R',
  Polity: 'LAW',
  Geography: 'GEO'
};

const weekdayLabels = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

const Dashboard = () => {
  const [subjects, setSubjects] = useState([]);
  const [todayProgress, setTodayProgress] = useState({});
  const [activeId, setActiveId] = useState(null);
  const [streak, setStreak] = useState(0);
  const [heatmapData, setHeatmapData] = useState([]);
  const [isResetting, setIsResetting] = useState(false);

  useEffect(() => {
    loadDashboard().catch((error) => {
      console.error('Failed to load dashboard:', error);
    });
  }, []);

  const loadDashboard = async () => {
    const [subjectsResponse, progressResponse, streakResponse, trendsResponse] = await Promise.all([
      subjectsAPI.getAll(),
      progressAPI.getToday(),
      statsAPI.getStreak(),
      statsAPI.getTrendData(84)
    ]);

    const normalizedSubjects = subjectsResponse.data.map(normalizeSubject);
    const progressBySubject = normalizedSubjects.reduce((acc, subject) => {
      const entries = progressResponse.data.filter((entry) => String(entry.subject_id) === subject.id);
      acc[subject.id] = buildProgressByGoal(entries);
      return acc;
    }, {});

    setSubjects(normalizedSubjects);
    setTodayProgress(progressBySubject);
    setStreak(streakResponse.data.current_streak || 0);
    setHeatmapData(trendsResponse.data.trend_data || []);
  };

  const getIcon = (subject) => subjectIcons[subject.name] || subject.name.charAt(0).toUpperCase();

  const getSubjectProgress = (subject) => {
    if (subject.goals.length === 0) return 0;

    const subjectProgress = todayProgress[subject.id] || {};
    const total = subject.goals.reduce((sum, goal) => {
      const completed = subjectProgress[goal.id]?.completed || 0;
      return sum + calculateProgress(completed, goal.target);
    }, 0);

    return Math.round(total / subject.goals.length);
  };

  const getSubjectSummary = (subject) => {
    const subjectProgress = todayProgress[subject.id] || {};
    return subject.goals
      .map((goal) => {
        const completed = subjectProgress[goal.id]?.completed || 0;
        const label = goal.name.split(' ')[0].toLowerCase();
        return `${completed}/${goal.target} ${label}`;
      })
      .join(' | ');
  };

  const getStats = () => {
    let totalTasks = 0;
    let doneTasks = 0;
    let subjectsDone = 0;
    let totalTarget = 0;
    let totalCompleted = 0;

    subjects.forEach((subject) => {
      const subjectProgress = todayProgress[subject.id] || {};
      let subjectTarget = 0;
      let subjectCompleted = 0;

      subject.goals.forEach((goal) => {
        totalTasks += 1;
        subjectTarget += goal.target;
        totalTarget += goal.target;

        const completed = subjectProgress[goal.id]?.completed || 0;
        const cappedCompleted = Math.min(completed, goal.target);
        subjectCompleted += cappedCompleted;
        totalCompleted += cappedCompleted;

        if (completed >= goal.target) {
          doneTasks += 1;
        }
      });

      if (subject.goals.length > 0 && subjectCompleted >= subjectTarget) {
        subjectsDone += 1;
      }
    });

    return {
      overall: totalTarget === 0 ? 0 : Math.round((totalCompleted / totalTarget) * 100),
      doneTasks,
      remaining: Math.max(totalTasks - doneTasks, 0),
      subjectsDone
    };
  };

  const adjustGoal = async (subject, goal, delta) => {
    const subjectProgress = todayProgress[subject.id] || {};
    const currentCompleted = subjectProgress[goal.id]?.completed || 0;
    const nextCompleted = Math.max(0, currentCompleted + delta);

    setTodayProgress((prev) => ({
      ...prev,
      [subject.id]: {
        ...(prev[subject.id] || {}),
        [goal.id]: { completed: nextCompleted }
      }
    }));

    try {
      await progressAPI.update({
        subject_id: Number(subject.id),
        goal_id: Number(goal.id),
        completed_count: nextCompleted
      });
      const trendsResponse = await statsAPI.getTrendData(84);
      const streakResponse = await statsAPI.getStreak();
      setHeatmapData(trendsResponse.data.trend_data || []);
      setStreak(streakResponse.data.current_streak || 0);
    } catch (error) {
      console.error('Failed to update progress:', error);
      await loadDashboard();
    }
  };

  const resetToday = async () => {
    const shouldReset = window.confirm('Reset all progress for today?');
    if (!shouldReset) return;

    setIsResetting(true);
    try {
      await progressAPI.resetToday();
      setTodayProgress({});
      setActiveId(null);
      const [trendsResponse, streakResponse] = await Promise.all([
        statsAPI.getTrendData(84),
        statsAPI.getStreak()
      ]);
      setHeatmapData(trendsResponse.data.trend_data || []);
      setStreak(streakResponse.data.current_streak || 0);
    } catch (error) {
      console.error('Failed to reset today:', error);
      await loadDashboard();
    } finally {
      setIsResetting(false);
    }
  };

  const activeSubject = subjects.find((subject) => subject.id === activeId);
  const stats = getStats();

  const getHeatLevel = (percentage) => {
    if (percentage >= 100) return 4;
    if (percentage >= 75) return 3;
    if (percentage >= 40) return 2;
    if (percentage > 0) return 1;
    return 0;
  };

  const buildHeatmapWeeks = () => {
    if (heatmapData.length === 0) return [];

    const firstDate = new Date(`${heatmapData[0].date}T00:00:00`);
    const startOffset = (firstDate.getDay() + 6) % 7;
    const totalCells = startOffset + heatmapData.length;
    const totalWeeks = Math.ceil(totalCells / 7);

    return Array.from({ length: totalWeeks }, (_, weekIndex) => {
      const days = Array.from({ length: 7 }, (_, dayIndex) => {
        const dataIndex = weekIndex * 7 + dayIndex - startOffset;
        return dataIndex >= 0 && dataIndex < heatmapData.length ? heatmapData[dataIndex] : null;
      });

      const firstRealDay = days.find(Boolean);
      const showMonth = firstRealDay && (
        weekIndex === 0 || new Date(`${firstRealDay.date}T00:00:00`).getDate() <= 7
      );

      return {
        label: showMonth
          ? new Date(`${firstRealDay.date}T00:00:00`).toLocaleDateString('en-IN', { month: 'short' })
          : '',
        days
      };
    });
  };

  const heatmapWeeks = buildHeatmapWeeks();

  return (
    <div className="tracker-dashboard">
      <div className="tracker-stats-row">
        <div className="tracker-stat-card">
          <div className="tracker-stat-label">Overall</div>
          <div className="tracker-stat-value">{stats.overall}%</div>
          <div className="tracker-stat-sub">today's goal</div>
        </div>
        <div className="tracker-stat-card">
          <div className="tracker-stat-label">Completed</div>
          <div className="tracker-stat-value">{stats.doneTasks}</div>
          <div className="tracker-stat-sub">tasks done</div>
        </div>
        <div className="tracker-stat-card">
          <div className="tracker-stat-label">Remaining</div>
          <div className="tracker-stat-value">{stats.remaining}</div>
          <div className="tracker-stat-sub">tasks left</div>
        </div>
        <div className="tracker-stat-card">
          <div className="tracker-stat-label">Subjects</div>
          <div className="tracker-stat-value">{stats.subjectsDone}/{subjects.length}</div>
          <div className="tracker-stat-sub">complete</div>
        </div>
      </div>

      <div className="tracker-section-header">
        <span className="tracker-section-title">Daily Goals</span>
        <span className="tracker-section-actions">
          <span className="tracker-section-hint">{streak} day streak</span>
          <button type="button" className="tracker-reset-btn" onClick={resetToday} disabled={isResetting}>
            {isResetting ? 'Resetting...' : 'Reset today'}
          </button>
        </span>
      </div>

      <div className="tracker-subject-grid">
        {subjects.map((subject) => {
          const percent = getSubjectProgress(subject);
          const percentColor = percent >= 100 ? 'var(--success)' : percent >= 50 ? subject.color : 'var(--muted)';

          return (
            <button
              key={subject.id}
              type="button"
              className={`tracker-subject-card ${activeId === subject.id ? 'active' : ''}`}
              onClick={() => setActiveId((current) => (current === subject.id ? null : subject.id))}
            >
              <span className="tracker-subject-header">
                <span className="tracker-subject-name">{subject.name}</span>
                <span
                  className="tracker-subject-icon"
                  style={{ backgroundColor: `${subject.color}22`, color: subject.color }}
                >
                  {getIcon(subject)}
                </span>
              </span>
              <span className="tracker-progress-track">
                <span
                  className="tracker-progress-fill"
                  style={{ width: `${percent}%`, backgroundColor: subject.color }}
                />
              </span>
              <span className="tracker-subject-footer">
                <span className="tracker-task-list">{getSubjectSummary(subject)}</span>
                <span className="tracker-pct" style={{ color: percentColor }}>{percent}%</span>
              </span>
            </button>
          );
        })}
      </div>

      <div className={`tracker-detail-panel ${activeSubject ? 'open' : ''}`}>
        {activeSubject ? (
          <>
            <div className="tracker-detail-title">
              <span style={{ color: activeSubject.color }}>{getIcon(activeSubject)}</span>
              <span>{activeSubject.name} daily tasks</span>
            </div>
            <div className="tracker-task-rows">
              {activeSubject.goals.map((goal) => {
                const completed = todayProgress[activeSubject.id]?.[goal.id]?.completed || 0;
                const isDone = completed >= goal.target;

                return (
                  <div key={goal.id} className="tracker-task-row">
                    <span className="tracker-task-label">
                      {goal.name}
                      <span>goal: {goal.target}</span>
                    </span>
                    <span className="tracker-task-controls">
                      <button type="button" className="tracker-btn-sm" onClick={() => adjustGoal(activeSubject, goal, -1)}>
                        -
                      </button>
                      <span className="tracker-task-count" style={{ color: activeSubject.color }}>
                        {completed}
                      </span>
                      <button type="button" className="tracker-btn-sm" onClick={() => adjustGoal(activeSubject, goal, 1)}>
                        +
                      </button>
                      <span className={`tracker-done-badge ${isDone ? 'done' : ''}`}>
                        {isDone ? 'Done' : 'Pending'}
                      </span>
                    </span>
                  </div>
                );
              })}
            </div>
          </>
        ) : null}
      </div>

      <div className="tracker-overall">
        <div className="tracker-ring" style={{ '--pct': `${stats.overall}%` }}>
          <span>{stats.overall}%</span>
        </div>
        <div className="tracker-ring-info">
          <h3>Today's progress</h3>
          <p>Tap a subject, then use plus or minus to update each daily task.</p>
          <div>{new Date().toLocaleDateString('en-IN', { weekday: 'long', month: 'short', day: 'numeric' })}</div>
        </div>
      </div>

      <div className="tracker-streak-card">
        <div className="tracker-streak-head">
          <div>
            <h3>Day-wise tracker</h3>
            <p>Last 84 days of study consistency</p>
          </div>
          <span>{streak} day streak</span>
        </div>

        <div className="tracker-heatmap-wrap">
          <div className="tracker-weekdays">
            <span />
            {weekdayLabels.map((label) => (
              <span key={label}>{label}</span>
            ))}
          </div>
          <div className="tracker-heatmap" aria-label="Day-wise study activity">
            {heatmapWeeks.map((week, weekIndex) => (
              <div className="tracker-heat-week" key={`week-${weekIndex}`}>
                <span className="tracker-heat-month">{week.label}</span>
                {week.days.map((day, dayIndex) => (
                  day ? (
                    <span
                      key={day.date}
                      className={`tracker-heat-cell level-${getHeatLevel(day.overall_percentage || 0)}`}
                      title={`${new Date(`${day.date}T00:00:00`).toLocaleDateString('en-IN', {
                        weekday: 'short',
                        month: 'short',
                        day: 'numeric'
                      })}: ${day.overall_percentage || 0}% complete`}
                    />
                  ) : (
                    <span
                      key={`blank-${weekIndex}-${dayIndex}`}
                      className="tracker-heat-cell blank"
                    />
                  )
                ))}
              </div>
            ))}
          </div>
        </div>

        <div className="tracker-heat-legend">
          <span>Less</span>
          <span className="tracker-heat-cell level-0" />
          <span className="tracker-heat-cell level-1" />
          <span className="tracker-heat-cell level-2" />
          <span className="tracker-heat-cell level-3" />
          <span className="tracker-heat-cell level-4" />
          <span>More</span>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

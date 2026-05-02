// src/utils/helpers.js
export const calculateProgress = (completed, target) => {
  if (target === 0) return 0;
  return Math.min(Math.round((completed / target) * 100), 100);
};

export const calculateOverallProgress = (subjects, progress) => {
  if (subjects.length === 0) return 0;
  
  let totalProgress = 0;
  subjects.forEach(subject => {
    const subjectProgress = progress[subject.id] || {};
    let subjectTotal = 0;
    let subjectGoalsCount = 0;

    subject.goals.forEach(goal => {
      const completed = subjectProgress[goal.id]?.completed || 0;
      subjectTotal += calculateProgress(completed, goal.target);
      subjectGoalsCount++;
    });

    if (subjectGoalsCount > 0) {
      totalProgress += subjectTotal / subjectGoalsCount;
    }
  });

  return Math.round(totalProgress / subjects.length);
};

export const formatDate = (date) => {
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  });
};

export const getStreakColor = (days) => {
  if (days === 0) return '#ef4444';
  if (days < 7) return '#f59e0b';
  if (days < 30) return '#10b981';
  return '#6366f1';
};

export const getDayOfWeek = (date) => {
  const days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  return days[new Date(date).getDay()];
};

export const getDateRange = (days) => {
  const endDate = new Date();
  const startDate = new Date(endDate);
  startDate.setDate(endDate.getDate() - days + 1);
  
  const dates = [];
  for (let i = 0; i < days; i++) {
    const date = new Date(startDate);
    date.setDate(startDate.getDate() + i);
    dates.push(date.toISOString().split('T')[0]);
  }
  
  return dates;
};

export const getEndOfDay = () => {
  const now = new Date();
  const end = new Date(now);
  end.setHours(23, 59, 59, 999);
  return end;
};

export const normalizeGoal = (goal) => ({
  id: String(goal.id),
  name: goal.goal_name,
  target: goal.daily_target,
  type: goal.target_type
});

export const normalizeSubject = (subject) => ({
  id: String(subject.id),
  name: subject.name,
  emoji: subject.emoji,
  color: subject.color,
  goals: (subject.goals || []).map(normalizeGoal)
});

export const buildProgressByGoal = (entries = []) =>
  entries.reduce((acc, entry) => {
    acc[String(entry.goal_id)] = { completed: entry.completed_count };
    return acc;
  }, {});

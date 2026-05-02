// src/utils/constants.js
export const SUBJECTS = [
  {
    id: 'maths',
    name: 'Maths',
    emoji: '📐',
    color: '#6366f1',
    goals: [
      { id: 'questions', name: 'Questions', target: 40, type: 'questions' }
    ]
  },
  {
    id: 'english',
    name: 'English',
    emoji: '📚',
    color: '#10b981',
    goals: [
      { id: 'words', name: 'New Words', target: 3, type: 'words' },
      { id: 'concepts', name: 'New Concepts', target: 1, type: 'concepts' },
      { id: 'questions', name: 'Concept Questions', target: 10, type: 'questions' }
    ]
  },
  {
    id: 'reasoning',
    name: 'Reasoning',
    emoji: '🧠',
    color: '#f59e0b',
    goals: [
      { id: 'questions', name: 'Questions', target: 40, type: 'questions' }
    ]
  },
  {
    id: 'polity',
    name: 'Polity',
    emoji: '⚖️',
    color: '#ef4444',
    goals: [
      { id: 'topics', name: 'New Topics', target: 1, type: 'topics' },
      { id: 'questions', name: 'Topic Questions', target: 10, type: 'questions' }
    ]
  },
  {
    id: 'geography',
    name: 'Geography',
    emoji: '🌍',
    color: '#06b6d4',
    goals: [
      { id: 'topics', name: 'New Topics', target: 1, type: 'topics' },
      { id: 'questions', name: 'Topic Questions', target: 10, type: 'questions' }
    ]
  }
];

export const THEMES = {
  LIGHT: 'light',
  DARK: 'dark'
};

export const DATE_FORMAT = 'YYYY-MM-DD';

export const GOALS_TYPES = {
  QUESTIONS: 'questions',
  WORDS: 'words',
  CONCEPTS: 'concepts',
  TOPICS: 'topics'
};

export const API_ERRORS = {
  UNAUTHORIZED: 'Unauthorized. Please login again.',
  NOT_FOUND: 'Resource not found.',
  VALIDATION_ERROR: 'Validation error. Please check your input.',
  SERVER_ERROR: 'Server error. Please try again later.'
};

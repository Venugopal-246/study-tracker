// src/services/api.js
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add auth token to requests
api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  error => Promise.reject(error)
);

// Handle response errors
api.interceptors.response.use(
  response => response,
  error => {
    const isAuthEndpoint = error.config?.url?.startsWith('/auth/');
    if (error.response?.status === 401 && !isAuthEndpoint) {
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// ==================== AUTH ENDPOINTS ====================
export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  logout: () => api.post('/auth/logout'),
  getProfile: () => api.get('/auth/profile'),
  updateProfile: (data) => api.put('/auth/profile', data)
};

// ==================== SUBJECTS ENDPOINTS ====================
export const subjectsAPI = {
  getAll: () => api.get('/subjects'),
  getById: (id) => api.get(`/subjects/${id}`),
  create: (data) => api.post('/subjects', data),
  update: (id, data) => api.put(`/subjects/${id}`, data),
  delete: (id) => api.delete(`/subjects/${id}`),
  getWithGoals: (id) => api.get(`/subjects/${id}/with-goals`)
};

// ==================== GOALS ENDPOINTS ====================
export const goalsAPI = {
  getBySubject: (subjectId) => api.get(`/subjects/${subjectId}/goals`),
  create: (subjectId, data) => api.post(`/subjects/${subjectId}/goals`, data),
  update: (id, data) => api.put(`/goals/${id}`, data),
  delete: (id) => api.delete(`/goals/${id}`)
};

// ==================== PROGRESS ENDPOINTS ====================
export const progressAPI = {
  getToday: () => api.get('/progress/today'),
  getByDate: (subjectId, date) => api.get(`/progress/${subjectId}`, { params: { date } }),
  update: (data) => api.post('/progress/update', data),
  resetToday: () => api.post('/progress/reset-today'),
  getHistory: (subjectId, days = 7) => api.get('/progress/history', { 
    params: { subject_id: subjectId, days } 
  }),
  getDailyData: (date) => api.get('/progress/daily', { params: { date } })
};

// ==================== STATS ENDPOINTS ====================
export const statsAPI = {
  getDaily: () => api.get('/stats/daily'),
  getWeekly: () => api.get('/stats/weekly'),
  getMonthly: () => api.get('/stats/monthly'),
  getStreak: () => api.get('/stats/streak'),
  getSubjectPerformance: () => api.get('/stats/subject-performance'),
  getTrendData: (days = 7) => api.get('/stats/trends', { params: { days } })
};

export default api;

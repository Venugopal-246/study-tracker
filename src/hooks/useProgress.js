// src/hooks/useProgress.js
import { useState, useEffect } from 'react';
import { progressAPI } from '../services/api';

export const useProgress = (subjectId = null, date = null) => {
  const [progress, setProgress] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (subjectId) {
      fetchProgress();
    }
  }, [subjectId, date]);

  const fetchProgress = async () => {
    try {
      setLoading(true);
      let response;
      
      if (date) {
        response = await progressAPI.getByDate(subjectId, date);
      } else if (subjectId) {
        response = await progressAPI.getByDate(subjectId);
      } else {
        response = await progressAPI.getToday();
      }
      
      setProgress(response.data);
      setError(null);
    } catch (err) {
      setError(err.message);
      console.error('Error fetching progress:', err);
    } finally {
      setLoading(false);
    }
  };

  const updateProgress = async (data) => {
    try {
      const response = await progressAPI.update(data);
      setProgress(response.data);
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  return {
    progress,
    loading,
    error,
    updateProgress,
    refetch: fetchProgress
  };
};

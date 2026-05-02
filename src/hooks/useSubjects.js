// src/hooks/useSubjects.js
import { useState, useEffect } from 'react';
import { subjectsAPI } from '../services/api';

export const useSubjects = () => {
  const [subjects, setSubjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchSubjects();
  }, []);

  const fetchSubjects = async () => {
    try {
      setLoading(true);
      const response = await subjectsAPI.getAll();
      setSubjects(response.data);
      setError(null);
    } catch (err) {
      setError(err.message);
      console.error('Error fetching subjects:', err);
    } finally {
      setLoading(false);
    }
  };

  const createSubject = async (data) => {
    try {
      const response = await subjectsAPI.create(data);
      setSubjects([...subjects, response.data]);
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  const updateSubject = async (id, data) => {
    try {
      const response = await subjectsAPI.update(id, data);
      setSubjects(subjects.map(s => s.id === id ? response.data : s));
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  const deleteSubject = async (id) => {
    try {
      await subjectsAPI.delete(id);
      setSubjects(subjects.filter(s => s.id !== id));
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  return {
    subjects,
    loading,
    error,
    fetchSubjects,
    createSubject,
    updateSubject,
    deleteSubject
  };
};

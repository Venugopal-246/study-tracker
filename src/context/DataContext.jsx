// src/context/DataContext.jsx
import React, { createContext, useState, useEffect } from 'react';

export const DataContext = createContext({
  subjects: [],
  progress: {},
  setSubjects: () => {},
  setProgress: () => {},
  updateProgress: () => {}
});

export const DataProvider = ({ children }) => {
  const [subjects, setSubjects] = useState([]);
  const [progress, setProgress] = useState({});

  const updateProgress = (subjectId, progressData) => {
    setProgress(prev => ({
      ...prev,
      [subjectId]: progressData
    }));
  };

  return (
    <DataContext.Provider value={{
      subjects,
      progress,
      setSubjects,
      setProgress,
      updateProgress
    }}>
      {children}
    </DataContext.Provider>
  );
};

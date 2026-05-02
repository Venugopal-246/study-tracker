// src/components/Layout.jsx
import React from 'react';
import Navbar from './Navbar';
import Toast from './Toast';
import './Layout.css';

const Layout = ({ children }) => {
  return (
    <div className="layout">
      <Navbar />
      <main className="main-content">
        {children}
      </main>
      <Toast />
    </div>
  );
};

export default Layout;

import React, { useContext } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';
import './Navbar.css';

const Navbar = () => {
  const { user, logout } = useContext(AuthContext);
  const location = useLocation();
  const today = new Date().toLocaleDateString('en-IN', {
    weekday: 'short',
    month: 'short',
    day: 'numeric'
  });

  return (
    <nav className="tracker-nav">
      <div className="tracker-nav-brand">
        <Link to="/">StudyTrack</Link>
        <span>{today}</span>
      </div>

      <div className="tracker-nav-links">
        <Link className={location.pathname === '/' ? 'active' : ''} to="/">Dashboard</Link>
        <Link className={location.pathname === '/settings' ? 'active' : ''} to="/settings">Settings</Link>
      </div>

      <div className="tracker-nav-user">
        <span>{user?.username}</span>
        <button type="button" onClick={logout}>Logout</button>
      </div>
    </nav>
  );
};

export default Navbar;

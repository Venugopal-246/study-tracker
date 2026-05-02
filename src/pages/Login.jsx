import React, { useContext, useState } from 'react';
import { AuthContext } from '../context/AuthContext';
import './Login.css';

const Login = () => {
  const { login, register } = useContext(AuthContext);
  const [isRegister, setIsRegister] = useState(false);
  const [form, setForm] = useState({
    username: '',
    email: '',
    password: '',
    password_confirm: ''
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const onChange = (event) => {
    setForm((prev) => ({ ...prev, [event.target.name]: event.target.value }));
  };

  const onSubmit = async (event) => {
    event.preventDefault();
    setError('');
    setLoading(true);
    try {
      if (isRegister) {
        await register(form);
      } else {
        await login({ username: form.username, password: form.password });
      }
    } catch (apiError) {
      const responseData = apiError.response?.data;
      let apiMessage = responseData?.error;
      if (!apiMessage && responseData?.errors) {
        // Flatten schema validation errors into a readable message.
        apiMessage = Object.values(responseData.errors)
          .flat()
          .join(', ');
      }
      apiMessage = apiMessage || 'Unable to authenticate. Please try again.';
      setError(apiMessage);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-card">
        <h1>Study Tracker</h1>
        <p className="subtitle">Track your daily goals and stay consistent.</p>

        <form onSubmit={onSubmit} className="login-form">
          <label htmlFor="username">Username</label>
          <input id="username" name="username" value={form.username} onChange={onChange} required />

          {isRegister && (
            <>
              <label htmlFor="email">Email</label>
              <input id="email" name="email" type="email" value={form.email} onChange={onChange} required />
            </>
          )}

          <label htmlFor="password">Password</label>
          <input id="password" name="password" type="password" value={form.password} onChange={onChange} required />

          {isRegister && (
            <>
              <label htmlFor="password_confirm">Confirm Password</label>
              <input
                id="password_confirm"
                name="password_confirm"
                type="password"
                value={form.password_confirm}
                onChange={onChange}
                required
              />
            </>
          )}

          {error ? <p className="error">{error}</p> : null}

          <button type="submit" disabled={loading}>
            {loading ? 'Please wait...' : isRegister ? 'Create account' : 'Login'}
          </button>
        </form>

        <button className="switch-btn" onClick={() => setIsRegister((prev) => !prev)}>
          {isRegister ? 'Already have an account? Login' : 'New user? Create account'}
        </button>
      </div>
    </div>
  );
};

export default Login;

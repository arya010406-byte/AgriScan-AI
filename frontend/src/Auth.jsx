
import { useState } from 'react';
import './App.css';

function Auth({ onBack, onLoginSuccess }) {
  const [isSignup, setIsSignup] = useState(false);
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    const endpoint = isSignup ? 'signup/' : 'login/';

    const payload = isSignup
      ? { username, email, password }
      : { username, password };

    try {
      const response = await fetch(
       'https://agriscan-ai-djz8.onrender.com/api/accounts/${endpoint}'
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(payload),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Something went wrong.');
      }

      sessionStorage.setItem('accessToken', data.access);
      sessionStorage.setItem('refreshToken', data.refresh);
      sessionStorage.setItem('username', data.username);

      onLoginSuccess(data.username);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card">

        <div style={{ fontSize: '42px', marginBottom: '12px' }}>
          🌱
        </div>

        <h1>{isSignup ? 'Create Account' : 'Welcome Back'}</h1>

        <p>
          {isSignup
            ? 'Join AgriScan AI and protect your crops.'
            : 'Login to continue to AgriScan AI.'}
        </p>

        <form onSubmit={handleSubmit}>
          <input
            type="text"
            placeholder="Username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
          />

          {isSignup && (
            <input
              type="email"
              placeholder="Email Address"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          )}

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />

          {error && (
            <p className="auth-error">{error}</p>
          )}

          <button type="submit" disabled={loading}>
            {loading
              ? 'Please wait...'
              : isSignup
                ? 'Create Account'
                : 'Login'}
          </button>
        </form>

        <p className="auth-switch">
          {isSignup
            ? 'Already have an account?'
            : "Don't have an account?"}

          <span
            onClick={() => {
              setIsSignup(!isSignup);
              setError('');
            }}
          >
            {isSignup ? ' Login' : ' Sign Up'}
          </span>
        </p>

        <button
          type="button"
          className="auth-back"
          onClick={onBack}
        >
          ← Back to Home
        </button>

      </div>
    </div>
  );
}

export default Auth;

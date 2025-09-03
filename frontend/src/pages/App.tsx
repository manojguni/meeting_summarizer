import React from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../state/AuthContext'

export const App: React.FC = () => {
  const { token } = useAuth()
  return (
    <div style={{ maxWidth: 720, margin: '2rem auto', fontFamily: 'system-ui, sans-serif' }}>
      <h1>AI Meeting Summarizer</h1>
      {token ? (
        <p>
          You are logged in. Go to <Link to="/dashboard">Dashboard</Link>.
        </p>
      ) : (
        <p>
          Please <Link to="/login">Login</Link> to continue.
        </p>
      )}
    </div>
  )
}



import React, { useState } from 'react'
import axios from 'axios'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../state/AuthContext'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export const Login: React.FC = () => {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState<string | null>(null)
  const { setToken } = useAuth()
  const navigate = useNavigate()

  const handleRegister = async () => {
    setError(null)
    try {
      await axios.post(`${API_BASE}/auth/register`, { email, password })
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Registration failed')
    }
  }

  const handleLogin = async () => {
    setError(null)
    try {
      const params = new URLSearchParams()
      params.set('username', email)
      params.set('password', password)
      const r = await axios.post(`${API_BASE}/auth/login`, params, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      })
      setToken(r.data.access_token)
      navigate('/dashboard')
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Login failed')
    }
  }

  return (
    <div style={{ maxWidth: 420, margin: '2rem auto', fontFamily: 'system-ui, sans-serif' }}>
      <h2>Login</h2>
      <label>Email</label>
      <input value={email} onChange={e => setEmail(e.target.value)} style={{ width: '100%', padding: 8, marginBottom: 8 }} />
      <label>Password</label>
      <input type="password" value={password} onChange={e => setPassword(e.target.value)} style={{ width: '100%', padding: 8, marginBottom: 8 }} />
      {error && <div style={{ color: 'red', marginBottom: 8 }}>{error}</div>}
      <div style={{ display: 'flex', gap: 8 }}>
        <button onClick={handleLogin}>Login</button>
        <button onClick={handleRegister} type="button">Register</button>
      </div>
    </div>
  )
}



import React, { useEffect, useState } from 'react'
import axios from 'axios'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../state/AuthContext'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

type Meeting = {
  id: number
  title: string
  status: string
  summary?: string | null
  created_at: string
  updated_at: string
}

export const Dashboard: React.FC = () => {
  const { token, setToken } = useAuth()
  const navigate = useNavigate()
  const [title, setTitle] = useState('')
  const [transcript, setTranscript] = useState('')
  const [items, setItems] = useState<Meeting[]>([])

  useEffect(() => {
    if (!token) return navigate('/login')
    load()
  }, [token])

  const load = async () => {
    const r = await axios.get<Meeting[]>(`${API_BASE}/meetings/`, {
      headers: { Authorization: `Bearer ${token}` },
    })
    setItems(r.data)
  }

  const createMeeting = async () => {
    await axios.post(
      `${API_BASE}/meetings/`,
      { title, transcript },
      { headers: { Authorization: `Bearer ${token}` } }
    )
    setTitle('')
    setTranscript('')
    await load()
  }

  return (
    <div style={{ maxWidth: 900, margin: '2rem auto', fontFamily: 'system-ui, sans-serif' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h2>Dashboard</h2>
        <button onClick={() => { setToken(null); navigate('/login') }}>Logout</button>
      </div>
      <section style={{ marginBottom: 24 }}>
        <h3>Create Meeting</h3>
        <input placeholder="Title" value={title} onChange={e => setTitle(e.target.value)} style={{ width: '100%', padding: 8, marginBottom: 8 }} />
        <textarea placeholder="Paste transcript" value={transcript} onChange={e => setTranscript(e.target.value)} rows={8} style={{ width: '100%', padding: 8 }} />
        <div style={{ marginTop: 8 }}>
          <button onClick={createMeeting}>Create & Summarize</button>
        </div>
      </section>
      <section>
        <h3>Your Meetings</h3>
        {items.map(m => (
          <div key={m.id} style={{ border: '1px solid #ddd', padding: 12, borderRadius: 8, marginBottom: 8 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between' }}>
              <strong>{m.title}</strong>
              <span>Status: {m.status}</span>
            </div>
            {m.summary && <pre style={{ whiteSpace: 'pre-wrap' }}>{m.summary}</pre>}
          </div>
        ))}
      </section>
    </div>
  )
}



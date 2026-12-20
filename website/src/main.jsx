import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

function App() {
  const [courses, setCourses] = useState([]);
  const [error, setError] = useState('');
  useEffect(() => {
    const base = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';
    fetch(`${base}/api/v1/courses`).then(async r => { if (!r.ok) throw new Error(`API error ${r.status}`); return r.json(); })
      .then(data => setCourses(data.data || [])).catch(e => setError(e.message));
  }, []);
  return <main><h1>Next Toppers</h1><p>Course catalog</p>{error && <p role="alert">{error}</p>}{courses.map(c => <article key={c.id}><h2>{c.name}</h2>{c.is_demo && <small>Demo data</small>}</article>)}</main>;
}

createRoot(document.getElementById('root')).render(<App />);

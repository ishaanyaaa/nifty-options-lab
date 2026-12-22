import { useEffect, useState } from 'react'
import './App.css'

type Coverage = { first_date: string | null; last_date: string | null; n_days: number; n_rows: number }

export default function App() {
  const [api, setApi] = useState<'checking' | 'up' | 'down'>('checking')
  const [cov, setCov] = useState<Coverage | null>(null)

  useEffect(() => {
    fetch('/api/health').then(r => setApi(r.ok ? 'up' : 'down')).catch(() => setApi('down'))
    fetch('/api/coverage').then(r => r.json()).then(setCov).catch(() => {})
  }, [])

  return (
    <main className="shell">
      <h1>NIFTY Options Lab</h1>
      <p className="sub">Options analytics: volatility surface, ML pricing, strategy builder</p>
      <section className="card">
        <h2>Backend</h2>
        <p className={`status ${api}`}>{api === 'up' ? 'Connected' : api === 'down' ? 'Not running' : 'Checking...'}</p>
      </section>
      <section className="card">
        <h2>Data coverage</h2>
        {cov && cov.n_days > 0 ? (
          <p>{cov.n_days} trading days ({cov.first_date} to {cov.last_date}), {cov.n_rows.toLocaleString()} rows</p>
        ) : (
          <p className="muted">No data loaded yet - finish Phase 1.</p>
        )}
      </section>
    </main>
  )
}

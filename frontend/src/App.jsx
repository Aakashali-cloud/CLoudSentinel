import { useEffect, useState } from 'react'

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000'
const DEMO = [
  { id: 1, title: 'S3 bucket is publicly accessible', severity: 'critical', resource: 's3://company-backups', source: 'Boto3' },
  { id: 2, title: 'SSH port 22 open to 0.0.0.0/0', severity: 'critical', resource: 'sg-0a91', source: 'Boto3' },
  { id: 3, title: 'Brute-force login attempts detected', severity: 'critical', resource: 'web-server-01', source: 'Wazuh' },
  { id: 4, title: 'IAM user without MFA', severity: 'high', resource: 'iam:user/ahmed.dev', source: 'Boto3' },
]

export default function App() {
  const [overview, setOverview] = useState(null)
  const [findings, setFindings] = useState(DEMO)
  const [filter, setFilter] = useState('all')

  async function load() {
    try {
      const [o, f] = await Promise.all([
        fetch(`${API}/api/overview`).then(r => r.json()),
        fetch(`${API}/api/findings`).then(r => r.json()),
      ])
      setOverview(o); if (Array.isArray(f) && f.length) setFindings(f)
    } catch { /* backend offline -> demo data stays */ }
  }
  useEffect(() => { load() }, [])

  async function runScan() {
    try { await fetch(`${API}/api/scan`, { method: 'POST' }); await load() } catch {}
  }

  const shown = findings.filter(f => filter === 'all' || f.severity === filter)
  return (
    <div className="wrap">
      <header>
        <div><h1>Cloud<span>Sentinel</span></h1><p>AWS production • ap-south-1 • Monitoring live</p></div>
        <button className="primary" onClick={runScan}>Run Scan</button>
      </header>
      <section className="cards">
        <div className="card"><label>Risk Score</label><strong>{overview?.risk_score ?? 68}/100</strong><p>High risk — action needed</p></div>
        <div className="card"><label>Critical Findings</label><strong className="red">{overview?.counts?.critical ?? 3}</strong><p>Config + threat</p></div>
        <div className="card"><label>CIS Compliance</label><strong>{overview?.cis_compliance_percent ?? 74}%</strong><p>37 of 50 checks passed</p></div>
        <div className="card"><label>Resources Monitored</label><strong>{overview?.resources_monitored ?? 42}</strong><p>EC2 • S3 • RDS • IAM • VPC</p></div>
      </section>
      <section className="card">
        <h2>Security Findings</h2>
        <div className="filters">
          {['all', 'critical', 'high', 'medium'].map(s =>
            <button key={s} className={filter === s ? 'on' : ''} onClick={() => setFilter(s)}>{s}</button>)}
        </div>
        {shown.map(f => (
          <div className="row" key={f.id}>
            <span className={`sev ${f.severity}`}>{f.severity}</span>
            <div><b>{f.title}</b><p>{f.resource} {f.cis_reference ? `• ${f.cis_reference}` : ''}</p></div>
            <span className="src">{f.source}</span>
          </div>
        ))}
      </section>
      <footer>Sprint 1 starter — screens for Resources, Threats, Containers, Compliance, Alerts, Reports and Settings are added sprint by sprint (see docs/ROADMAP.md).</footer>
    </div>
  )
}

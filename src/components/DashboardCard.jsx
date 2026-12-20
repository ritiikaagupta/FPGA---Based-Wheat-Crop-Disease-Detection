import { ArrowUpRight } from 'lucide-react'
export default function DashboardCard({ icon: Icon, label, value = '—', note = 'Awaiting connected data', tone = 'sage' }) {
  return <article className="metric-card">
    <div className={`metric-icon ${tone}`}>{Icon && <Icon size={19} strokeWidth={1.8} />}</div>
    <div className="metric-label">{label}</div>
    <div className="metric-value">{value}</div>
    <div className="metric-note">{note}</div>
    <ArrowUpRight className="metric-arrow" size={17} />
  </article>
}

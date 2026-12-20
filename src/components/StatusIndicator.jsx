export default function StatusIndicator({ status = 'unavailable', label }) {
  const known = {
    connected: ['status-dot connected', label || 'Connected'],
    online: ['status-dot connected', label || 'Online'],
    loading: ['status-dot loading', label || 'Checking'],
    unavailable: ['status-dot', label || 'Not connected'],
    error: ['status-dot error', label || 'Connection error'],
  }
  const [className, text] = known[status] || known.unavailable
  return <span className="status-wrap"><i className={className} />{text}</span>
}

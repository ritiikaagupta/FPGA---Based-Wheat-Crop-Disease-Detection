import { NavLink } from 'react-router-dom'
import { LayoutDashboard, ScanSearch, Cpu, Activity } from 'lucide-react'
export default function Sidebar(){return <aside className="dashboard-sidebar"><span className="eyebrow">WORKSPACE</span><NavLink to="/research"><LayoutDashboard size={17}/> Research overview</NavLink><NavLink to="/detect"><ScanSearch size={17}/> Disease detection</NavLink><NavLink to="/fpga"><Cpu size={17}/> FPGA monitor</NavLink><div className="sidebar-note"><Activity size={17}/><b>System status</b><span>Waiting for backend connection</span></div></aside>}

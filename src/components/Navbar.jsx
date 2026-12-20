import { useState } from 'react'
import { NavLink, Link } from 'react-router-dom'
import { Menu, X, Sprout, ChevronDown } from 'lucide-react'
const links = [{to:'/',label:'Overview'},{to:'/detect',label:'Disease detection'},{to:'/research',label:'Research'},{to:'/fpga',label:'FPGA monitor'}]
export default function Navbar() {
  const [open, setOpen] = useState(false)
  return <header className="site-header"><nav className="navbar shell" aria-label="Main navigation">
    <Link to="/" className="brand" onClick={() => setOpen(false)}><span className="brand-mark"><Sprout size={22}/></span><span>WHEATWISE<span className="brand-ai"> AI</span><small>EDGE INTELLIGENCE FOR CROPS</small></span></Link>
    <div className={`nav-links ${open ? 'nav-open' : ''}`}>{links.map(item=><NavLink key={item.to} to={item.to} end={item.to==='/'} onClick={()=>setOpen(false)} className={({isActive})=>isActive?'nav-link active':'nav-link'}>{item.label}</NavLink>)}<Link to="/detect" className="nav-cta" onClick={()=>setOpen(false)}>Start detection <ChevronDown size={15}/></Link></div>
    <button className="mobile-menu" aria-label={open?'Close menu':'Open menu'} onClick={()=>setOpen(!open)}>{open?<X/>:<Menu/>}</button>
  </nav></header>
}

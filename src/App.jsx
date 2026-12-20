import { Routes, Route, useLocation } from 'react-router-dom'
import { useEffect } from 'react'
import Navbar from './components/Navbar'
import Footer from './components/Footer'
import LandingPage from './pages/LandingPage'
import DetectionPage from './pages/DetectionPage'
import ResearchPage from './pages/ResearchPage'
import FpgaPage from './pages/FpgaPage'

function ScrollToTop() {
  const { pathname } = useLocation();

  useEffect(() => {
    window.scrollTo(0, 0);
  }, [pathname]);

  return null;
}

export default function App(){return <><ScrollToTop/><Navbar/><Routes><Route path="/" element={<LandingPage/>}/><Route path="/detect" element={<DetectionPage/>}/><Route path="/research" element={<ResearchPage/>}/><Route path="/fpga" element={<FpgaPage/>}/><Route path="*" element={<LandingPage/>}/></Routes><Footer/></>}

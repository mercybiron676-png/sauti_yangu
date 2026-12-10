import { NavLink } from 'react-router-dom'

const links = [
  { to: '/', label: 'Home', icon: 'bi-house-door-fill' },
  { to: '/about', label: 'About Us', icon: 'bi-people-fill' },
  { to: '/services', label: 'Services', icon: 'bi-gear-fill' },
  { to: '/how-it-works', label: 'How It Works', icon: 'bi-question-circle-fill' },
  { to: '/contact', label: 'Contact Us', icon: 'bi-envelope-fill' },
  { to: '/donate', label: 'Donate', icon: 'bi-heart-fill' }
]

function Ribbon() {
  return (
    <svg viewBox="0 0 100 130" width="70" height="90" aria-hidden="true">
      <path d="M50 8 C28 8 22 34 36 54 C44 66 56 84 62 112 L76 104 C70 80 62 66 56 54 C44 36 50 22 50 22 Z"
        fill="#f08ad8" />
      <path d="M50 8 C72 8 78 34 64 54 C56 66 44 84 38 112 L24 104 C30 80 38 66 44 54 C56 36 50 22 50 22 Z"
        fill="#d96bc4" />
    </svg>
  )
}

function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <Ribbon />
        <div className="brand-name">Sauti Yangu</div>
      </div>

      <nav className="side-nav">
        {links.map(l => (
          <NavLink key={l.to} to={l.to} end={l.to === '/'}
            className={({ isActive }) => 'side-link' + (isActive ? ' active' : '')}>
            <i className={`bi ${l.icon}`}></i>
            <span>{l.label}</span>
          </NavLink>
        ))}
        <button className="side-link quick-exit"
          onClick={() => window.location.replace('https://www.google.com')}>
          <i className="bi bi-box-arrow-right"></i>
          <span>Quick Exit</span>
        </button>
      </nav>
    </aside>
  )
}

export default Sidebar
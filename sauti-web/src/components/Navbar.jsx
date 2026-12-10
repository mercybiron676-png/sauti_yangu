import { NavLink } from 'react-router-dom'

function Navbar() {
  return (
    <nav className="navbar navbar-expand-md bg-light border-bottom">
      <div className="container">
        <NavLink to="/" className="navbar-brand fw-bold">Sauti Yangu</NavLink>
        <button className="navbar-toggler" type="button"
          data-bs-toggle="collapse" data-bs-target="#menu">
          <span className="navbar-toggler-icon"></span>
        </button>
        <div className="collapse navbar-collapse" id="menu">
          <ul className="navbar-nav ms-auto align-items-md-center gap-md-2">
            <li className="nav-item"><NavLink to="/" className="nav-link">Home</NavLink></li>
            <li className="nav-item"><NavLink to="/about" className="nav-link">About Us</NavLink></li>
            <li className="nav-item"><NavLink to="/services" className="nav-link">Services</NavLink></li>
            <li className="nav-item"><NavLink to="/how-it-works" className="nav-link">How It Works</NavLink></li>
            <li className="nav-item"><NavLink to="/contact" className="nav-link">Contact Us</NavLink></li>
            <li className="nav-item">
              <button className="btn btn-danger btn-sm"
                onClick={() => window.location.replace('https://www.google.com')}>
                Quick Exit
              </button>
            </li>
          </ul>
        </div>
      </div>
    </nav>
  )
}

export default Navbar
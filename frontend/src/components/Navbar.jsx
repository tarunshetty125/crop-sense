import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import './Navbar.css';

export default function Navbar() {
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  const isActive = (path) => location.pathname === path;

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <nav className="navbar" id="main-navbar">
      <div className="navbar-inner">
        <Link to="/" className="navbar-logo" id="nav-logo">
          <span className="logo-icon">🌾</span>
          <span className="logo-text">CropSense</span>
        </Link>

        <div className="navbar-links">
          {user ? (
            <>
              <Link to="/dashboard" className={`nav-link ${isActive('/dashboard') ? 'active' : ''}`} id="nav-dashboard">Dashboard</Link>
              <Link to="/predict" className={`nav-link ${isActive('/predict') ? 'active' : ''}`} id="nav-predict">Predict</Link>
              <Link to="/fertilizer" className={`nav-link ${isActive('/fertilizer') ? 'active' : ''}`} id="nav-fertilizer">Fertilizer</Link>
              <Link to="/disease" className={`nav-link ${isActive('/disease') ? 'active' : ''}`} id="nav-disease">Disease</Link>
              <Link to="/weather" className={`nav-link ${isActive('/weather') ? 'active' : ''}`} id="nav-weather">Weather</Link>
              <Link to="/yield" className={`nav-link ${isActive('/yield') ? 'active' : ''}`} id="nav-yield">Yield</Link>
              <Link to="/insights" className={`nav-link ${isActive('/insights') ? 'active' : ''}`} id="nav-insights">Insights</Link>
              <Link to="/crops" className={`nav-link ${isActive('/crops') ? 'active' : ''}`} id="nav-crops">Crops</Link>
              <div className="nav-user">
                <span className="nav-user-name">{user.name?.charAt(0)?.toUpperCase()}</span>
                <button onClick={handleLogout} className="btn-ghost nav-logout" id="nav-logout">Logout</button>
              </div>
            </>
          ) : (
            <>
              <Link to="/crops" className={`nav-link ${isActive('/crops') ? 'active' : ''}`}>Crops</Link>
              <Link to="/insights" className={`nav-link ${isActive('/insights') ? 'active' : ''}`}>Insights</Link>
              <Link to="/weather" className={`nav-link ${isActive('/weather') ? 'active' : ''}`}>Weather</Link>
              <Link to="/login" className="btn btn-primary btn-nav" id="nav-login">Get Started</Link>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}

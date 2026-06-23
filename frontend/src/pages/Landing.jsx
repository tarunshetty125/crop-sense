import { Link } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import './Landing.css';

export default function Landing() {
  const { user } = useAuth();

  return (
    <div className="landing" id="landing-page">
      {/* Hero */}
      <section className="hero" id="hero-section">
        <div className="hero-bg">
          <div className="hero-orb hero-orb-1"></div>
          <div className="hero-orb hero-orb-2"></div>
          <div className="hero-orb hero-orb-3"></div>
        </div>
        <div className="hero-content">
          <span className="hero-badge animate-in">🌱 AI-Powered Agriculture</span>
          <h1 className="hero-title animate-in" style={{ animationDelay: '0.1s' }}>
            Smart Crop Intelligence<br />
            <span className="hero-highlight">for Modern Farmers</span>
          </h1>
          <p className="hero-subtitle animate-in" style={{ animationDelay: '0.2s' }}>
            Harness machine learning to predict the perfect crop, recommend fertilizers,
            and detect plant diseases — all from one powerful platform.
          </p>
          <div className="hero-actions animate-in" style={{ animationDelay: '0.3s' }}>
            <Link to={user ? '/dashboard' : '/register'} className="btn btn-primary btn-lg" id="hero-cta">
              {user ? 'Go to Dashboard' : 'Get Started Free'}
            </Link>
            <Link to="/insights" className="btn btn-secondary btn-lg" id="hero-insights">
              View ML Insights
            </Link>
          </div>
          <div className="hero-stats animate-in" style={{ animationDelay: '0.4s' }}>
            <div className="hero-stat">
              <span className="stat-number">22</span>
              <span className="stat-label">Crop Types</span>
            </div>
            <div className="stat-divider"></div>
            <div className="hero-stat">
              <span className="stat-number">5</span>
              <span className="stat-label">ML Models</span>
            </div>
            <div className="stat-divider"></div>
            <div className="hero-stat">
              <span className="stat-number">98%</span>
              <span className="stat-label">Accuracy</span>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="features-section" id="features">
        <div className="container">
          <h2 className="section-title">Three Powerful ML Modules</h2>
          <p className="section-subtitle">Each module uses trained machine learning models — no API calls, real predictions.</p>
          <div className="features-grid">
            <div className="feature-card glass-card" id="feature-crop">
              <div className="feature-icon">🌾</div>
              <h3>Crop Recommendation</h3>
              <p>Input soil nutrients (N, P, K), temperature, humidity, pH, and rainfall to get the best crop prediction with confidence scores.</p>
              <div className="feature-tech">Random Forest • 5 Algorithm Comparison</div>
            </div>
            <div className="feature-card glass-card" id="feature-fertilizer">
              <div className="feature-icon">🧪</div>
              <h3>Fertilizer Advisor</h3>
              <p>Get precise fertilizer recommendations based on your soil type, crop, and nutrient levels. Includes application tips.</p>
              <div className="feature-tech">Decision Tree Classifier</div>
            </div>
            <div className="feature-card glass-card" id="feature-disease">
              <div className="feature-icon">🦠</div>
              <h3>Disease Detection</h3>
              <p>Upload a leaf image to detect plant diseases instantly. Get severity levels and treatment suggestions.</p>
              <div className="feature-tech">Image Classification • Random Forest</div>
            </div>
          </div>
        </div>
      </section>

      {/* Tech Stack */}
      <section className="tech-section" id="tech-stack">
        <div className="container">
          <h2 className="section-title">Built with Modern Tech</h2>
          <div className="tech-grid">
            {[
              { icon: '🐍', name: 'Python', desc: 'Backend & ML' },
              { icon: '⚛️', name: 'React', desc: 'Frontend UI' },
              { icon: '🤖', name: 'scikit-learn', desc: 'ML Models' },
              { icon: '🗄️', name: 'MySQL', desc: 'Database' },
              { icon: '🌐', name: 'Flask', desc: 'REST API' },
              { icon: '📊', name: 'Seaborn', desc: 'Visualizations' },
            ].map((tech) => (
              <div className="tech-card glass-card" key={tech.name}>
                <span className="tech-icon">{tech.icon}</span>
                <span className="tech-name">{tech.name}</span>
                <span className="tech-desc">{tech.desc}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="cta-section" id="cta">
        <div className="container">
          <div className="cta-card glass-card">
            <h2>Ready to grow smarter?</h2>
            <p>Start making data-driven farming decisions today.</p>
            <Link to={user ? '/predict' : '/register'} className="btn btn-primary btn-lg">
              {user ? 'Make a Prediction' : 'Create Free Account'}
            </Link>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="footer" id="footer">
        <div className="container">
          <div className="footer-content">
            <span className="footer-logo">🌾 CropSense</span>
            <span className="footer-text">ML-Powered Crop Intelligence Platform • Data Science Project</span>
          </div>
        </div>
      </footer>
    </div>
  );
}

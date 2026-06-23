import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { apiFetch } from '../utils/api';
import './Dashboard.css';

export default function Dashboard() {
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    apiFetch('/analytics/summary').then(setStats).catch(() => {});
    apiFetch('/predict/crop/history').then(d => setHistory(d.history?.slice(0, 5) || [])).catch(() => {});
  }, []);

  return (
    <div className="page-wrapper" id="dashboard-page">
      <div className="container">
        <div className="dash-welcome animate-in">
          <h1>Welcome back, {user?.name || 'Farmer'} 👋</h1>
          <p>Here's your CropSense dashboard overview.</p>
        </div>

        {/* Quick Actions */}
        <div className="dash-actions animate-in" style={{ animationDelay: '0.1s' }}>
          <Link to="/predict" className="action-card glass-card" id="action-crop">
            <span className="action-icon">🌾</span>
            <h3>Crop Prediction</h3>
            <p>Predict the best crop</p>
          </Link>
          <Link to="/fertilizer" className="action-card glass-card" id="action-fert">
            <span className="action-icon">🧪</span>
            <h3>Fertilizer Advisor</h3>
            <p>Get fertilizer recommendations</p>
          </Link>
          <Link to="/disease" className="action-card glass-card" id="action-disease">
            <span className="action-icon">🦠</span>
            <h3>Disease Detection</h3>
            <p>Upload a leaf image</p>
          </Link>
        </div>

        {/* Stats */}
        <div className="dash-stats animate-in" style={{ animationDelay: '0.2s' }}>
          <div className="stat-card glass-card">
            <span className="stat-icon">🌱</span>
            <span className="stat-val">{stats?.total_crop_predictions || 0}</span>
            <span className="stat-lbl">Crop Predictions</span>
          </div>
          <div className="stat-card glass-card">
            <span className="stat-icon">🧪</span>
            <span className="stat-val">{stats?.total_fertilizer_predictions || 0}</span>
            <span className="stat-lbl">Fertilizer Recs</span>
          </div>
          <div className="stat-card glass-card">
            <span className="stat-icon">🦠</span>
            <span className="stat-val">{stats?.total_disease_detections || 0}</span>
            <span className="stat-lbl">Disease Scans</span>
          </div>
          <div className="stat-card glass-card">
            <span className="stat-icon">⭐</span>
            <span className="stat-val">{stats?.most_predicted_crop || 'N/A'}</span>
            <span className="stat-lbl">Top Crop</span>
          </div>
        </div>

        {/* Recent History */}
        <div className="dash-history animate-in" style={{ animationDelay: '0.3s' }}>
          <h2>Recent Predictions</h2>
          {history.length === 0 ? (
            <div className="empty-state glass-card">
              <p>No predictions yet. <Link to="/predict">Make your first prediction →</Link></p>
            </div>
          ) : (
            <div className="history-list">
              {history.map((item, i) => (
                <div key={i} className="history-item glass-card">
                  <div className="history-crop">{item.predicted_crop}</div>
                  <div className="history-conf">{item.confidence ? (item.confidence * 100).toFixed(1) : '—'}%</div>
                  <div className="history-date">{item.created_at ? new Date(item.created_at).toLocaleDateString() : ''}</div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

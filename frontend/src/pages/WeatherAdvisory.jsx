import { useState } from 'react';
import { apiFetch } from '../utils/api';
import './WeatherAdvisory.css';

const SEASONS = ['Kharif', 'Rabi', 'Summer', 'Winter'];
const CROPS = ['Rice', 'Wheat', 'Maize', 'Cotton', 'Sugarcane', 'Banana', 'Mango', 'Tomato', 'Potato', 'Apple', 'Grapes', 'Coffee'];

export default function WeatherAdvisory() {
  const [values, setValues] = useState({
    temperature: 30, humidity: 65, rainfall: 80, wind_speed: 12, season: 'Kharif', crop: 'Rice',
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (key, val) => setValues(prev => ({ ...prev, [key]: val }));

  const handleSubmit = async () => {
    setLoading(true); setError(''); setResult(null);
    try {
      const data = await apiFetch('/advisory/weather', {
        method: 'POST',
        body: JSON.stringify({
          ...values,
          temperature: parseFloat(values.temperature),
          humidity: parseFloat(values.humidity),
          rainfall: parseFloat(values.rainfall),
          wind_speed: parseFloat(values.wind_speed),
        }),
      });
      setResult(data);
    } catch (err) { setError(err.message); }
    finally { setLoading(false); }
  };

  const riskColor = (level) => {
    if (level === 'Low') return 'var(--green-400)';
    if (level === 'Medium') return 'var(--amber-400)';
    return '#ef4444';
  };

  const severityBg = (s) => {
    if (s === 'critical') return 'rgba(239, 68, 68, 0.08)';
    if (s === 'warning') return 'rgba(245, 158, 11, 0.08)';
    return 'rgba(34, 197, 94, 0.08)';
  };

  const severityBorder = (s) => {
    if (s === 'critical') return '#ef4444';
    if (s === 'warning') return '#f59e0b';
    return 'var(--green-500)';
  };

  return (
    <div className="page-wrapper" id="weather-page">
      <div className="container">
        <div className="page-header">
          <h1>🌦️ Weather Advisory</h1>
          <p>Get smart farming recommendations based on current weather conditions</p>
        </div>
        <div className="weather-layout">
          {/* Form */}
          <div className="glass-card animate-in weather-form" id="weather-form">
            <h2 className="form-title">⛅ Weather Conditions</h2>
            <p className="form-subtitle">Enter current or expected weather data</p>
            <div className="weather-form-grid">
              <div className="form-group">
                <label className="input-label">🌡️ Temperature (°C)</label>
                <div className="slider-row">
                  <input type="range" className="slider-input" min="0" max="50" value={values.temperature}
                    onChange={e => handleChange('temperature', e.target.value)}
                    style={{ '--progress': `${(values.temperature / 50) * 100}%` }} id="w-temp" />
                  <span className="slider-val">{values.temperature}°C</span>
                </div>
              </div>
              <div className="form-group">
                <label className="input-label">💧 Humidity (%)</label>
                <div className="slider-row">
                  <input type="range" className="slider-input" min="0" max="100" value={values.humidity}
                    onChange={e => handleChange('humidity', e.target.value)}
                    style={{ '--progress': `${values.humidity}%` }} id="w-humidity" />
                  <span className="slider-val">{values.humidity}%</span>
                </div>
              </div>
              <div className="form-group">
                <label className="input-label">🌧️ Rainfall (mm)</label>
                <div className="slider-row">
                  <input type="range" className="slider-input" min="0" max="400" value={values.rainfall}
                    onChange={e => handleChange('rainfall', e.target.value)}
                    style={{ '--progress': `${(values.rainfall / 400) * 100}%` }} id="w-rain" />
                  <span className="slider-val">{values.rainfall}mm</span>
                </div>
              </div>
              <div className="form-group">
                <label className="input-label">💨 Wind Speed (km/h)</label>
                <div className="slider-row">
                  <input type="range" className="slider-input" min="0" max="80" value={values.wind_speed}
                    onChange={e => handleChange('wind_speed', e.target.value)}
                    style={{ '--progress': `${(values.wind_speed / 80) * 100}%` }} id="w-wind" />
                  <span className="slider-val">{values.wind_speed}km/h</span>
                </div>
              </div>
              <div className="form-group">
                <label className="input-label">📅 Season</label>
                <select className="input-field" value={values.season}
                  onChange={e => handleChange('season', e.target.value)} id="w-season">
                  {SEASONS.map(s => <option key={s} value={s}>{s}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">🌾 Crop</label>
                <select className="input-field" value={values.crop}
                  onChange={e => handleChange('crop', e.target.value)} id="w-crop">
                  {CROPS.map(c => <option key={c} value={c}>{c}</option>)}
                </select>
              </div>
            </div>
            <button onClick={handleSubmit} className="btn btn-primary btn-full" disabled={loading} id="weather-submit">
              {loading ? '🔄 Analyzing...' : '🌦️ Get Advisory'}
            </button>
          </div>

          {/* Results */}
          <div className="weather-result-area">
            {loading && <div className="glass-card result-loading"><div className="spinner"></div><p>Analyzing weather conditions...</p></div>}
            {error && <div className="glass-card result-error"><p>❌ {error}</p></div>}
            {result && (
              <div className="weather-result animate-in">
                {/* Risk Score */}
                <div className="glass-card risk-card" id="risk-card">
                  <div className="risk-circle" style={{ '--risk-color': riskColor(result.risk_level) }}>
                    <span className="risk-score">{result.overall_score}</span>
                    <span className="risk-label">/ 100</span>
                  </div>
                  <div>
                    <h3>Farm Safety Score</h3>
                    <span className="risk-level" style={{ color: riskColor(result.risk_level) }}>
                      {result.risk_level} Risk
                    </span>
                  </div>
                </div>

                {/* Advisories */}
                <div className="advisory-list">
                  {result.advisories.map((adv, i) => (
                    <div key={i} className="glass-card advisory-card"
                      style={{ background: severityBg(adv.severity), borderLeft: `3px solid ${severityBorder(adv.severity)}` }}
                      id={`advisory-${i}`}>
                      <h4>{adv.type}</h4>
                      <p className="adv-message">{adv.message}</p>
                      <div className="adv-action">
                        <span className="adv-action-label">🛠️ Action:</span>
                        <span>{adv.action}</span>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Season tip */}
                <div className="glass-card season-tip" id="season-tip">
                  <h4>📅 Seasonal Guidance</h4>
                  <p>{result.seasonal_tip}</p>
                </div>
              </div>
            )}
            {!result && !loading && !error && (
              <div className="glass-card result-empty">
                <span className="empty-icon">🌦️</span>
                <h3>Enter Weather Data</h3>
                <p>Input current weather conditions to receive personalized farming advisories and risk assessments.</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

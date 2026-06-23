import { useState } from 'react';
import { apiFetch } from '../utils/api';
import './YieldEstimator.css';

const CROPS = ['Rice', 'Wheat', 'Maize', 'Cotton', 'Sugarcane', 'Banana', 'Mango', 'Apple', 'Grapes', 'Tomato', 'Potato', 'Onion', 'Chickpea', 'Lentil', 'Coffee', 'Jute', 'Coconut', 'Papaya', 'Orange'];
const SOIL_TYPES = ['Loamy', 'Black', 'Red', 'Sandy', 'Clayey'];
const IRRIGATION = ['Drip', 'Sprinkler', 'Flood', 'Rainfed', 'Canal'];
const FERTILIZER = ['High', 'Moderate', 'Low', 'Organic', 'None'];

export default function YieldEstimator() {
  const [values, setValues] = useState({
    crop: 'Rice', area_acres: 5, soil_type: 'Loamy',
    irrigation: 'Drip', fertilizer_usage: 'Moderate',
    temperature: 28, rainfall: 120,
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (key, val) => setValues(prev => ({ ...prev, [key]: val }));

  const handleSubmit = async () => {
    setLoading(true); setError(''); setResult(null);
    try {
      const data = await apiFetch('/predict/yield', {
        method: 'POST',
        body: JSON.stringify({
          ...values,
          area_acres: parseFloat(values.area_acres),
          temperature: parseFloat(values.temperature),
          rainfall: parseFloat(values.rainfall),
        }),
      });
      setResult(data);
    } catch (err) { setError(err.message); }
    finally { setLoading(false); }
  };

  const impactColor = (i) => {
    if (i === 'positive') return 'var(--green-400)';
    if (i === 'negative') return '#ef4444';
    return 'var(--text-muted)';
  };

  const impactIcon = (i) => {
    if (i === 'positive') return '▲';
    if (i === 'negative') return '▼';
    return '●';
  };

  const formatCurrency = (val) => {
    if (val >= 10000000) return `₹${(val / 10000000).toFixed(2)} Cr`;
    if (val >= 100000) return `₹${(val / 100000).toFixed(2)} L`;
    if (val >= 1000) return `₹${(val / 1000).toFixed(1)}K`;
    return `₹${val}`;
  };

  return (
    <div className="page-wrapper" id="yield-page">
      <div className="container">
        <div className="page-header">
          <h1>📊 Yield Estimator</h1>
          <p>Estimate expected crop yield and revenue based on farm conditions</p>
        </div>
        <div className="yield-layout">
          {/* Form */}
          <div className="glass-card animate-in yield-form" id="yield-form">
            <h2 className="form-title">🚜 Farm Details</h2>
            <p className="form-subtitle">Enter your farm conditions and growing inputs</p>
            <div className="yield-form-grid">
              <div className="form-group">
                <label className="input-label">🌾 Crop</label>
                <select className="input-field" value={values.crop}
                  onChange={e => handleChange('crop', e.target.value)} id="y-crop">
                  {CROPS.map(c => <option key={c} value={c}>{c}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">📐 Area (acres)</label>
                <input type="number" className="input-field" value={values.area_acres}
                  onChange={e => handleChange('area_acres', e.target.value)}
                  min="0.5" max="1000" step="0.5" id="y-area" />
              </div>
              <div className="form-group">
                <label className="input-label">🏔️ Soil Type</label>
                <select className="input-field" value={values.soil_type}
                  onChange={e => handleChange('soil_type', e.target.value)} id="y-soil">
                  {SOIL_TYPES.map(s => <option key={s} value={s}>{s}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">💧 Irrigation</label>
                <select className="input-field" value={values.irrigation}
                  onChange={e => handleChange('irrigation', e.target.value)} id="y-irr">
                  {IRRIGATION.map(i => <option key={i} value={i}>{i}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">🧪 Fertilizer Usage</label>
                <select className="input-field" value={values.fertilizer_usage}
                  onChange={e => handleChange('fertilizer_usage', e.target.value)} id="y-fert">
                  {FERTILIZER.map(f => <option key={f} value={f}>{f}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">🌡️ Avg Temperature (°C)</label>
                <div className="slider-row">
                  <input type="range" className="slider-input" min="5" max="45" value={values.temperature}
                    onChange={e => handleChange('temperature', e.target.value)}
                    style={{ '--progress': `${((values.temperature - 5) / 40) * 100}%` }} id="y-temp" />
                  <span className="slider-val">{values.temperature}°C</span>
                </div>
              </div>
              <div className="form-group full-width">
                <label className="input-label">🌧️ Avg Monthly Rainfall (mm)</label>
                <div className="slider-row">
                  <input type="range" className="slider-input" min="0" max="400" value={values.rainfall}
                    onChange={e => handleChange('rainfall', e.target.value)}
                    style={{ '--progress': `${(values.rainfall / 400) * 100}%` }} id="y-rain" />
                  <span className="slider-val">{values.rainfall}mm</span>
                </div>
              </div>
            </div>
            <button onClick={handleSubmit} className="btn btn-primary btn-full" disabled={loading} id="yield-submit">
              {loading ? '🔄 Estimating...' : '📊 Estimate Yield'}
            </button>
          </div>

          {/* Results */}
          <div className="yield-result-area">
            {loading && <div className="glass-card result-loading"><div className="spinner"></div><p>Calculating yield estimate...</p></div>}
            {error && <div className="glass-card result-error"><p>❌ {error}</p></div>}
            {result && (
              <div className="yield-result animate-in">
                {/* Big Numbers */}
                <div className="yield-summary glass-card" id="yield-summary">
                  <div className="yield-big-number">
                    <span className="yield-total">{result.total_yield}</span>
                    <span className="yield-unit">{result.yield_unit}</span>
                  </div>
                  <p className="yield-desc">Total estimated yield for <strong>{result.area_acres} acres</strong> of <strong>{result.crop}</strong></p>
                  <div className="yield-stats">
                    <div className="yield-stat">
                      <span className="stat-label">Per Acre</span>
                      <span className="stat-value">{result.yield_per_acre} T</span>
                    </div>
                    <div className="yield-stat revenue">
                      <span className="stat-label">Est. Revenue</span>
                      <span className="stat-value">{formatCurrency(result.estimated_revenue)}</span>
                    </div>
                  </div>
                </div>

                {/* Factors Breakdown */}
                <div className="glass-card factors-card" id="factors-card">
                  <h3>📈 Factor Breakdown</h3>
                  <div className="factors-list">
                    {result.factors.map((f, i) => (
                      <div key={i} className="factor-row">
                        <span className="factor-name">{f.factor}</span>
                        <span className="factor-value">{f.value}</span>
                        <span className="factor-impact" style={{ color: impactColor(f.impact) }}>
                          {impactIcon(f.impact)}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Tips */}
                <div className="glass-card tips-card" id="tips-card">
                  <h3>💡 Improvement Tips</h3>
                  <ul className="tips-list">
                    {result.improvement_tips.map((tip, i) => (
                      <li key={i}>{tip}</li>
                    ))}
                  </ul>
                </div>
              </div>
            )}
            {!result && !loading && !error && (
              <div className="glass-card result-empty">
                <span className="empty-icon">📊</span>
                <h3>Enter Farm Details</h3>
                <p>Provide your crop, area, soil, irrigation and weather data to get a yield estimate with revenue projection.</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

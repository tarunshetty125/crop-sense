import { useState } from 'react';
import { apiFetch } from '../utils/api';
import { SOIL_TYPES, CROP_TYPES } from '../utils/constants';
import './Fertilizer.css';

export default function Fertilizer() {
  const [values, setValues] = useState({
    temperature: 26, humidity: 60, moisture: 40,
    soil_type: 'Loamy', crop_type: 'Wheat',
    nitrogen: 40, phosphorus: 30, potassium: 30,
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (key, val) => setValues(prev => ({ ...prev, [key]: val }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(''); setLoading(true); setResult(null);
    try {
      const data = await apiFetch('/predict/fertilizer', {
        method: 'POST',
        body: JSON.stringify({
          ...values,
          temperature: parseFloat(values.temperature),
          humidity: parseFloat(values.humidity),
          moisture: parseFloat(values.moisture),
          nitrogen: parseFloat(values.nitrogen),
          phosphorus: parseFloat(values.phosphorus),
          potassium: parseFloat(values.potassium),
        }),
      });
      setResult(data);
    } catch (err) { setError(err.message); }
    finally { setLoading(false); }
  };

  return (
    <div className="page-wrapper" id="fertilizer-page">
      <div className="container">
        <div className="page-header">
          <h1>🧪 Fertilizer Advisor</h1>
          <p>Get ML-powered fertilizer recommendations for your crop and soil conditions</p>
        </div>
        <div className="fert-layout">
          <form onSubmit={handleSubmit} className="fert-form glass-card animate-in" id="fert-form">
            <div className="fert-grid">
              <div className="form-group">
                <label className="input-label">Temperature (°C)</label>
                <input type="number" className="input-field" value={values.temperature}
                  onChange={e => handleChange('temperature', e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="input-label">Humidity (%)</label>
                <input type="number" className="input-field" value={values.humidity}
                  onChange={e => handleChange('humidity', e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="input-label">Moisture (%)</label>
                <input type="number" className="input-field" value={values.moisture}
                  onChange={e => handleChange('moisture', e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="input-label">Soil Type</label>
                <select className="input-field" value={values.soil_type}
                  onChange={e => handleChange('soil_type', e.target.value)}>
                  {SOIL_TYPES.map(s => <option key={s} value={s}>{s}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">Crop Type</label>
                <select className="input-field" value={values.crop_type}
                  onChange={e => handleChange('crop_type', e.target.value)}>
                  {CROP_TYPES.map(c => <option key={c} value={c}>{c}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="input-label">Nitrogen (kg/ha)</label>
                <input type="number" className="input-field" value={values.nitrogen}
                  onChange={e => handleChange('nitrogen', e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="input-label">Phosphorus (kg/ha)</label>
                <input type="number" className="input-field" value={values.phosphorus}
                  onChange={e => handleChange('phosphorus', e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="input-label">Potassium (kg/ha)</label>
                <input type="number" className="input-field" value={values.potassium}
                  onChange={e => handleChange('potassium', e.target.value)} required />
              </div>
            </div>
            <button type="submit" className="btn btn-primary btn-full" disabled={loading} id="fert-submit">
              {loading ? '🔄 Analyzing...' : '🧪 Recommend Fertilizer'}
            </button>
          </form>

          <div className="fert-result-area">
            {loading && <div className="glass-card result-loading"><div className="spinner"></div><p>Analyzing soil conditions...</p></div>}
            {error && <div className="glass-card result-error"><p>❌ {error}</p></div>}
            {result && (
              <div className="fert-result glass-card animate-in" id="fert-result">
                <div className="fert-result-header">
                  <span className="fert-icon">🧪</span>
                  <h2>{result.recommended_fertilizer}</h2>
                  <div className="confidence-bar"><div className="confidence-fill" style={{ width: `${result.confidence}%` }}></div></div>
                  <span className="confidence-text">{result.confidence}% confidence</span>
                </div>
                <div className="fert-tip">
                  <h3>📋 Application Guide</h3>
                  <p>{result.application_tip}</p>
                </div>
              </div>
            )}
            {!result && !loading && !error && (
              <div className="glass-card result-empty"><span className="empty-icon">🧪</span><h3>Ready to Analyze</h3><p>Enter your soil and crop details for a fertilizer recommendation.</p></div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

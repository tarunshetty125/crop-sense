import { useState } from 'react';
import { apiFetch } from '../utils/api';
import { SLIDER_CONFIG, CROP_EMOJIS } from '../utils/constants';
import './CropPredict.css';

export default function CropPredict() {
  const [values, setValues] = useState({
    N: 50, P: 50, K: 50,
    temperature: 25, humidity: 70, ph: 6.5, rainfall: 100,
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (key, val) => {
    setValues(prev => ({ ...prev, [key]: parseFloat(val) }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    setResult(null);
    try {
      const data = await apiFetch('/predict/crop', {
        method: 'POST',
        body: JSON.stringify(values),
      });
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-wrapper" id="predict-page">
      <div className="container">
        <div className="page-header">
          <h1>🌾 Crop Recommendation</h1>
          <p>Enter your soil and climate parameters to get AI-powered crop suggestions</p>
        </div>

        <div className="predict-layout">
          {/* Input Form */}
          <form onSubmit={handleSubmit} className="predict-form glass-card animate-in" id="predict-form">
            <h2>Input Parameters</h2>
            {Object.entries(SLIDER_CONFIG).map(([key, config]) => (
              <div className="slider-group" key={key}>
                <div className="slider-header">
                  <label className="slider-label">{config.label}</label>
                  <span className="slider-value">
                    {values[key]} <small>{config.unit}</small>
                  </span>
                </div>
                <input
                  type="range"
                  className="slider-input"
                  min={config.min}
                  max={config.max}
                  step={config.step}
                  value={values[key]}
                  onChange={e => handleChange(key, e.target.value)}
                  id={`slider-${key}`}
                  style={{
                    '--progress': `${((values[key] - config.min) / (config.max - config.min)) * 100}%`
                  }}
                />
                <div className="slider-range">
                  <span>{config.min}</span>
                  <span>{config.max}</span>
                </div>
              </div>
            ))}
            <button type="submit" className="btn btn-primary btn-full" disabled={loading} id="predict-submit">
              {loading ? '🔄 Analyzing...' : '🌱 Predict Best Crop'}
            </button>
          </form>

          {/* Results */}
          <div className="predict-results">
            {loading && (
              <div className="result-loading glass-card">
                <div className="spinner"></div>
                <p>Running ML model prediction...</p>
              </div>
            )}

            {error && (
              <div className="result-error glass-card">
                <p>❌ {error}</p>
              </div>
            )}

            {result && (
              <div className="result-card glass-card animate-in" id="prediction-result">
                <div className="result-main">
                  <span className="result-emoji">
                    {CROP_EMOJIS[result.predicted_crop] || '🌿'}
                  </span>
                  <h2 className="result-crop">{result.predicted_crop}</h2>
                  <div className="result-confidence">
                    <div className="confidence-bar">
                      <div
                        className="confidence-fill"
                        style={{ width: `${result.confidence}%` }}
                      ></div>
                    </div>
                    <span className="confidence-text">{result.confidence}% confidence</span>
                  </div>
                </div>

                <div className="result-alternatives">
                  <h3>Top 3 Recommendations</h3>
                  {result.top_3?.map((item, i) => (
                    <div className="alt-item" key={i}>
                      <div className="alt-info">
                        <span className="alt-rank">#{i + 1}</span>
                        <span className="alt-emoji">{CROP_EMOJIS[item.crop] || '🌿'}</span>
                        <span className="alt-name">{item.crop}</span>
                      </div>
                      <div className="alt-bar-wrapper">
                        <div className="alt-bar" style={{ width: `${item.confidence}%` }}></div>
                        <span className="alt-conf">{item.confidence}%</span>
                      </div>
                    </div>
                  ))}
                </div>

                <div className="result-params">
                  <h3>Input Summary</h3>
                  <div className="param-grid">
                    {Object.entries(SLIDER_CONFIG).map(([key, config]) => (
                      <div className="param-item" key={key}>
                        <span className="param-label">{config.label}</span>
                        <span className="param-value">{values[key]} {config.unit}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {!result && !loading && !error && (
              <div className="result-empty glass-card">
                <span className="empty-icon">🎯</span>
                <h3>Ready to Predict</h3>
                <p>Adjust the sliders and click "Predict Best Crop" to get AI-powered recommendations.</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

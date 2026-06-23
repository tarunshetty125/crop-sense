import { useState } from 'react';
import { apiFetch, apiUpload } from '../utils/api';
import './Disease.css';

const LEAF_COLORS = ['Green', 'Dark Green', 'Yellow', 'Yellowing', 'Brown', 'Browning', 'White', 'Pale', 'Orange', 'Rust', 'Reddish'];
const SPOT_PATTERNS = ['None', 'Circular', 'Round Spots', 'Irregular', 'Water-soaked', 'Powdery', 'White Patches', 'Orange Pustules', 'Rusty'];
const WILTING_LEVELS = ['None', 'Mild', 'Severe'];
const LEAF_TEXTURES = ['Smooth', 'Normal', 'Rough', 'Bumpy', 'Powdery', 'Fuzzy', 'Dry', 'Crispy', 'Papery'];
const PLANT_TYPES = ['Rice', 'Wheat', 'Maize', 'Cotton', 'Tomato', 'Potato', 'Sugarcane', 'Banana', 'Mango', 'Apple', 'Grape', 'Other'];

export default function Disease() {
  const [activeTab, setActiveTab] = useState('manual');

  // Image upload state
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);

  // Manual input state
  const [manualValues, setManualValues] = useState({
    plant_type: 'Rice',
    leaf_color: 'Green',
    spot_pattern: 'None',
    wilting: 'None',
    temperature: 28,
    humidity: 70,
    leaf_texture: 'Normal',
  });

  // Shared state
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [dragActive, setDragActive] = useState(false);

  // ─── Image Upload Handlers ───
  const handleFile = (f) => {
    if (!f) return;
    setFile(f);
    setPreview(URL.createObjectURL(f));
    setResult(null);
    setError('');
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDragActive(false);
    handleFile(e.dataTransfer.files[0]);
  };

  const handleImageSubmit = async () => {
    if (!file) { setError('Please select an image'); return; }
    setError(''); setLoading(true); setResult(null);
    try {
      const formData = new FormData();
      formData.append('image', file);
      const data = await apiUpload('/predict/disease', formData);
      setResult(data);
    } catch (err) { setError(err.message); }
    finally { setLoading(false); }
  };

  // ─── Manual Input Handlers ───
  const handleManualChange = (key, val) => {
    setManualValues(prev => ({ ...prev, [key]: val }));
  };

  const handleManualSubmit = async () => {
    setError(''); setLoading(true); setResult(null);
    try {
      const data = await apiFetch('/predict/disease/manual', {
        method: 'POST',
        body: JSON.stringify({
          ...manualValues,
          temperature: parseFloat(manualValues.temperature),
          humidity: parseFloat(manualValues.humidity),
        }),
      });
      setResult(data);
    } catch (err) { setError(err.message); }
    finally { setLoading(false); }
  };

  const severityColor = (s) => {
    if (!s) return 'var(--text-muted)';
    const sl = s.toLowerCase();
    if (sl.includes('high')) return 'var(--red-400)';
    if (sl.includes('medium')) return 'var(--amber-400)';
    if (sl.includes('low')) return 'var(--green-400)';
    if (sl === 'none') return 'var(--green-400)';
    return 'var(--amber-400)';
  };

  return (
    <div className="page-wrapper" id="disease-page">
      <div className="container">
        <div className="page-header">
          <h1>🦠 Disease Detection</h1>
          <p>Detect plant diseases using image analysis or manual symptom input</p>
        </div>

        {/* Tabs */}
        <div className="tabs animate-in" id="disease-tabs">
          <button className={`tab-btn ${activeTab === 'manual' ? 'active' : ''}`}
            onClick={() => { setActiveTab('manual'); setResult(null); setError(''); }} id="tab-manual">
            📝 Manual Input
          </button>
          <button className={`tab-btn ${activeTab === 'image' ? 'active' : ''}`}
            onClick={() => { setActiveTab('image'); setResult(null); setError(''); }} id="tab-image">
            📸 Image Upload
          </button>
        </div>

        <div className="disease-layout">
          {/* ─── Manual Input Form ─── */}
          {activeTab === 'manual' && (
            <div className="manual-form glass-card animate-in" id="manual-form">
              <h2 className="form-title">🌿 Plant Symptoms</h2>
              <p className="form-subtitle">Describe the observed plant conditions</p>

              <div className="disease-form-grid">
                <div className="form-group">
                  <label className="input-label">Plant Type</label>
                  <select className="input-field" value={manualValues.plant_type}
                    onChange={e => handleManualChange('plant_type', e.target.value)} id="input-plant-type">
                    {PLANT_TYPES.map(p => <option key={p} value={p}>{p}</option>)}
                  </select>
                </div>

                <div className="form-group">
                  <label className="input-label">Leaf Color</label>
                  <select className="input-field" value={manualValues.leaf_color}
                    onChange={e => handleManualChange('leaf_color', e.target.value)} id="input-leaf-color">
                    {LEAF_COLORS.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </div>

                <div className="form-group">
                  <label className="input-label">Spot Pattern</label>
                  <select className="input-field" value={manualValues.spot_pattern}
                    onChange={e => handleManualChange('spot_pattern', e.target.value)} id="input-spot-pattern">
                    {SPOT_PATTERNS.map(s => <option key={s} value={s}>{s}</option>)}
                  </select>
                </div>

                <div className="form-group">
                  <label className="input-label">Wilting Level</label>
                  <select className="input-field" value={manualValues.wilting}
                    onChange={e => handleManualChange('wilting', e.target.value)} id="input-wilting">
                    {WILTING_LEVELS.map(w => <option key={w} value={w}>{w}</option>)}
                  </select>
                </div>

                <div className="form-group">
                  <label className="input-label">Leaf Texture</label>
                  <select className="input-field" value={manualValues.leaf_texture}
                    onChange={e => handleManualChange('leaf_texture', e.target.value)} id="input-leaf-texture">
                    {LEAF_TEXTURES.map(t => <option key={t} value={t}>{t}</option>)}
                  </select>
                </div>

                <div className="form-group">
                  <label className="input-label">Temperature (°C)</label>
                  <input type="number" className="input-field" value={manualValues.temperature}
                    onChange={e => handleManualChange('temperature', e.target.value)}
                    min="5" max="50" id="input-temp" />
                </div>

                <div className="form-group full-width">
                  <label className="input-label">Humidity (%)</label>
                  <div className="slider-compact">
                    <input type="range" className="slider-input" min="10" max="100" value={manualValues.humidity}
                      onChange={e => handleManualChange('humidity', e.target.value)}
                      style={{ '--progress': `${((manualValues.humidity - 10) / 90) * 100}%` }}
                      id="input-humidity" />
                    <span className="slider-value-compact">{manualValues.humidity}%</span>
                  </div>
                </div>
              </div>

              <button onClick={handleManualSubmit} className="btn btn-primary btn-full" disabled={loading} id="manual-submit">
                {loading ? '🔄 Analyzing Symptoms...' : '🔬 Diagnose Disease'}
              </button>
            </div>
          )}

          {/* ─── Image Upload ─── */}
          {activeTab === 'image' && (
            <div className="upload-section glass-card animate-in" id="upload-section">
              <h2 className="form-title">📸 Leaf Image</h2>
              <p className="form-subtitle">Upload or drag a photo of the affected leaf</p>
              <div
                className={`drop-zone ${dragActive ? 'drag-active' : ''} ${preview ? 'has-preview' : ''}`}
                onDragOver={e => { e.preventDefault(); setDragActive(true); }}
                onDragLeave={() => setDragActive(false)}
                onDrop={handleDrop}
                onClick={() => document.getElementById('file-input').click()}
                id="drop-zone"
              >
                {preview ? (
                  <img src={preview} alt="Leaf preview" className="preview-img" />
                ) : (
                  <div className="drop-content">
                    <span className="drop-icon">📸</span>
                    <h3>Drop leaf image here</h3>
                    <p>or click to browse</p>
                    <span className="drop-formats">JPG, PNG, WEBP</span>
                  </div>
                )}
                <input type="file" id="file-input" accept="image/*" onChange={e => handleFile(e.target.files[0])} hidden />
              </div>
              {file && <p className="file-name">{file.name}</p>}
              <button onClick={handleImageSubmit} className="btn btn-primary btn-full" disabled={loading || !file} id="image-submit">
                {loading ? '🔄 Analyzing Image...' : '🔬 Detect from Image'}
              </button>
            </div>
          )}

          {/* ─── Results ─── */}
          <div className="disease-result-area">
            {loading && (
              <div className="glass-card result-loading">
                <div className="spinner"></div>
                <p>{activeTab === 'manual' ? 'Analyzing symptoms...' : 'Analyzing leaf image...'}</p>
              </div>
            )}
            {error && <div className="glass-card result-error"><p>❌ {error}</p></div>}
            {result && (
              <div className="disease-result glass-card animate-in" id="disease-result">
                <div className="disease-header">
                  <span className="disease-icon">{result.detected_disease === 'Healthy' ? '✅' : '🦠'}</span>
                  <h2>{result.detected_disease}</h2>
                  <div className="confidence-bar">
                    <div className="confidence-fill" style={{ width: `${result.confidence}%` }}></div>
                  </div>
                  <span className="confidence-text">{result.confidence}% confidence</span>
                </div>
                <div className="disease-details">
                  <div className="detail-row">
                    <span className="detail-label">Severity</span>
                    <span className="detail-value" style={{ color: severityColor(result.severity) }}>
                      {result.severity}
                    </span>
                  </div>
                  <div className="detail-row">
                    <span className="detail-label">Method</span>
                    <span className="detail-value">
                      {result.method === 'manual_symptom_analysis' ? '📝 Manual Symptom Analysis' : '📸 Image Analysis'}
                    </span>
                  </div>

                  {/* Top 3 Diseases (for manual) */}
                  {result.top_3 && (
                    <div className="detail-section">
                      <h3>🏆 Top Diagnoses</h3>
                      <div className="diagnosis-list">
                        {result.top_3.map((item, i) => (
                          <div className="diagnosis-item" key={i}>
                            <div className="diag-info">
                              <span className="diag-rank">#{i + 1}</span>
                              <span className="diag-name">{item.disease}</span>
                            </div>
                            <div className="alt-bar-wrapper">
                              <div className="alt-bar" style={{ width: `${item.confidence}%` }}></div>
                              <span className="alt-conf">{item.confidence}%</span>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  <div className="detail-section">
                    <h3>📖 Description</h3>
                    <p>{result.description}</p>
                  </div>
                  <div className="detail-section treatment">
                    <h3>💊 Treatment</h3>
                    <p>{result.treatment}</p>
                  </div>
                </div>
              </div>
            )}
            {!result && !loading && !error && (
              <div className="glass-card result-empty">
                <span className="empty-icon">🔬</span>
                <h3>Ready to Diagnose</h3>
                <p>
                  {activeTab === 'manual'
                    ? 'Fill in the plant symptoms and click "Diagnose Disease" to get an ML-powered analysis.'
                    : 'Drag & drop or click to upload a plant leaf image for disease analysis.'}
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

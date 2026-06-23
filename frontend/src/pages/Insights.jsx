import { useState, useEffect } from 'react';
import { apiFetch, API_BASE_URL } from '../utils/api';
import './Insights.css';

export default function Insights() {
  const [plots, setPlots] = useState([]);
  const [modelResults, setModelResults] = useState({});
  const [activeTab, setActiveTab] = useState('eda');
  const [selectedPlot, setSelectedPlot] = useState(null);

  useEffect(() => {
    apiFetch('/eda/plots').then(d => setPlots(d.plots || [])).catch(() => {});
    apiFetch('/eda/model-results').then(d => setModelResults(d.results || {})).catch(() => {});
  }, []);

  const tabs = [
    { id: 'eda', label: '📊 EDA Plots', icon: '📊' },
    { id: 'models', label: '🤖 Model Comparison', icon: '🤖' },
  ];

  const modelNames = Object.keys(modelResults);

  return (
    <div className="page-wrapper" id="insights-page">
      <div className="container">
        <div className="page-header">
          <h1>📈 ML Insights & EDA</h1>
          <p>Explore the data analysis and model training results behind CropSense</p>
        </div>

        <div className="tabs animate-in">
          {tabs.map(tab => (
            <button key={tab.id} className={`tab-btn ${activeTab === tab.id ? 'active' : ''}`}
              onClick={() => setActiveTab(tab.id)} id={`tab-${tab.id}`}>
              {tab.label}
            </button>
          ))}
        </div>

        {activeTab === 'eda' && (
          <div className="plots-grid animate-fade">
            {plots.length === 0 ? (
              <div className="glass-card result-empty" style={{ gridColumn: '1 / -1' }}>
                <p>No EDA plots found. Run the training scripts first.</p>
              </div>
            ) : plots.map((plot, i) => (
              <div key={i} className="plot-card glass-card" onClick={() => setSelectedPlot(plot)} id={`plot-${i}`}>
                <img src={`${API_BASE_URL}/eda/plots/${plot.filename}`} alt={plot.name} className="plot-img" loading="lazy" />
                <span className="plot-name">{plot.name}</span>
              </div>
            ))}
          </div>
        )}

        {activeTab === 'models' && (
          <div className="models-section animate-fade">
            <div className="models-grid">
              {modelNames.map((name, i) => {
                const r = modelResults[name];
                return (
                  <div key={i} className="model-card glass-card" id={`model-${i}`}>
                    <h3>{name}</h3>
                    <div className="model-metric">
                      <span className="metric-label">Test Accuracy</span>
                      <div className="metric-bar-wrap">
                        <div className="metric-bar" style={{ width: `${(r.accuracy * 100)}%` }}></div>
                      </div>
                      <span className="metric-value">{(r.accuracy * 100).toFixed(2)}%</span>
                    </div>
                    <div className="model-metric">
                      <span className="metric-label">CV Score</span>
                      <div className="metric-bar-wrap">
                        <div className="metric-bar cv" style={{ width: `${(r.cv_mean * 100)}%` }}></div>
                      </div>
                      <span className="metric-value">{(r.cv_mean * 100).toFixed(2)}% ± {(r.cv_std * 100).toFixed(2)}%</span>
                    </div>
                  </div>
                );
              })}
            </div>
            {modelNames.length === 0 && (
              <div className="glass-card result-empty"><p>No model results. Run train_crop_model.py first.</p></div>
            )}
          </div>
        )}

        {/* Lightbox */}
        {selectedPlot && (
          <div className="lightbox" onClick={() => setSelectedPlot(null)} id="lightbox">
            <div className="lightbox-content" onClick={e => e.stopPropagation()}>
              <button className="lightbox-close" onClick={() => setSelectedPlot(null)}>×</button>
              <img src={`${API_BASE_URL}/eda/plots/${selectedPlot.filename}`} alt={selectedPlot.name} />
              <p className="lightbox-caption">{selectedPlot.name}</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

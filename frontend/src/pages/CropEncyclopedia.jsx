import { useState, useEffect } from 'react';
import { apiFetch } from '../utils/api';
import { CROP_EMOJIS, CROP_CATEGORIES } from '../utils/constants';
import './CropEncyclopedia.css';

export default function CropEncyclopedia() {
  const [crops, setCrops] = useState([]);
  const [filter, setFilter] = useState('All');
  const [search, setSearch] = useState('');
  const [selected, setSelected] = useState(null);

  useEffect(() => {
    apiFetch('/crops').then(d => setCrops(d.crops || [])).catch(() => {});
  }, []);

  const filtered = crops.filter(c => {
    const matchCategory = filter === 'All' || c.category === filter;
    const matchSearch = c.name?.toLowerCase().includes(search.toLowerCase());
    return matchCategory && matchSearch;
  });

  return (
    <div className="page-wrapper" id="crops-page">
      <div className="container">
        <div className="page-header">
          <h1>📚 Crop Encyclopedia</h1>
          <p>Explore all 22 crops with their ideal growing conditions</p>
        </div>

        <div className="crops-filters animate-in">
          <input type="text" className="input-field search-input" placeholder="🔍 Search crops..."
            value={search} onChange={e => setSearch(e.target.value)} id="crop-search" />
          <div className="filter-pills">
            {CROP_CATEGORIES.map(cat => (
              <button key={cat} className={`pill ${filter === cat ? 'active' : ''}`}
                onClick={() => setFilter(cat)}>{cat}</button>
            ))}
          </div>
        </div>

        <div className="crops-grid animate-in" style={{ animationDelay: '0.1s' }}>
          {filtered.map((crop, i) => (
            <div key={i} className="crop-card glass-card" onClick={() => setSelected(crop)} id={`crop-${crop.name}`}>
              <span className="crop-emoji">{CROP_EMOJIS[crop.name] || '🌿'}</span>
              <h3>{crop.name}</h3>
              <span className="crop-category">{crop.category}</span>
              <span className="crop-season">{crop.season}</span>
            </div>
          ))}
          {filtered.length === 0 && (
            <div className="glass-card result-empty" style={{ gridColumn: '1 / -1' }}>
              <p>No crops found matching your search.</p>
            </div>
          )}
        </div>

        {/* Detail Modal */}
        {selected && (
          <div className="crop-modal" onClick={() => setSelected(null)} id="crop-modal">
            <div className="crop-modal-content glass-card animate-in" onClick={e => e.stopPropagation()}>
              <button className="lightbox-close" onClick={() => setSelected(null)}>×</button>
              <div className="modal-header">
                <span className="modal-emoji">{CROP_EMOJIS[selected.name] || '🌿'}</span>
                <div>
                  <h2>{selected.name}</h2>
                  {selected.scientific_name && <span className="scientific">{selected.scientific_name}</span>}
                </div>
              </div>
              <div className="modal-tags">
                <span className="tag">{selected.category}</span>
                <span className="tag">{selected.season}</span>
              </div>
              <p className="modal-desc">{selected.description}</p>

              <h3 className="modal-section-title">Ideal Growing Conditions</h3>
              <div className="conditions-grid">
                {[
                  { label: 'Nitrogen', value: selected.avg_nitrogen || selected.avg_n, unit: 'kg/ha' },
                  { label: 'Phosphorus', value: selected.avg_phosphorus || selected.avg_p, unit: 'kg/ha' },
                  { label: 'Potassium', value: selected.avg_potassium || selected.avg_k, unit: 'kg/ha' },
                  { label: 'Temperature', value: selected.avg_temperature || selected.avg_temp, unit: '°C' },
                  { label: 'Humidity', value: selected.avg_humidity, unit: '%' },
                  { label: 'pH', value: selected.avg_ph, unit: '' },
                  { label: 'Rainfall', value: selected.avg_rainfall, unit: 'mm' },
                ].map((item, i) => (
                  <div key={i} className="condition-item">
                    <span className="cond-label">{item.label}</span>
                    <span className="cond-value">{item.value} {item.unit}</span>
                  </div>
                ))}
              </div>

              {(selected.growing_tips) && (
                <>
                  <h3 className="modal-section-title">Growing Tips</h3>
                  <p className="modal-tips">{selected.growing_tips}</p>
                </>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

# 🌾 CropSense — Complete Technical Audit

> **Project**: CropSense — ML Crop Intelligence Platform  
> **Date**: June 2026  
> **Stack**: React + Flask + MySQL + scikit-learn  

---

## 1. System Architecture

![System Architecture](diagrams/01_system_architecture.png)

The application follows a **3-tier architecture**:
- **Frontend (React + Vite)** — 10 pages with glassmorphism dark UI
- **Backend (Flask REST API)** — 15+ endpoints, JWT auth, ML inference
- **Database (MySQL/XAMPP)** — 6 tables for persistence

---

## 2. ML Pipeline

![ML Pipeline](diagrams/02_ml_pipeline.png)

Three trained ML models + two rule-based engines:

| Module | Algorithm | Accuracy | Features | Classes |
|--------|----------|----------|----------|---------|
| Crop Recommendation | Random Forest (best of 5) | **98.41%** | 7 | 22 crops |
| Fertilizer Advisor | Decision Tree | **99.50%** | 8 | 7 fertilizers |
| Disease Detection | Random Forest (150 trees) | **99.00%** | 27 | 5 diseases |
| Weather Advisory | Rule Engine | N/A | 6 | Risk scoring |
| Yield Estimator | Factor Model | N/A | 7 | 20 crops |

### Model Comparison (Crop Module)
Five algorithms were compared. Random Forest won:

| Model | Accuracy |
|-------|----------|
| **Random Forest** | **98.41%** |
| SVM | 97.27% |
| Decision Tree | 97.05% |
| KNN | 96.59% |
| Logistic Regression | 95.23% |

![Accuracy Comparison](diagrams/07_accuracy_comparison.png)

### EDA Plots Generated

| Plot | Description |
|------|-------------|
| `correlation_heatmap.png` | Feature correlations (N, P, K, temp, humidity, pH, rainfall) |
| `model_comparison.png` | Bar chart of 5 model accuracies |
| `confusion_matrix.png` | Crop model predictions vs actual |
| `feature_importance.png` | Top features for crop prediction |
| `crop_distribution.png` | Samples per crop class |
| `feature_distributions.png` | Histograms of all 7 features |
| `boxplot_nutrients.png` | NPK distribution across crops |
| `temp_vs_rainfall.png` | Scatter plot of environmental features |
| `disease_distribution.png` | Disease class balance |
| `disease_feature_importance.png` | Top 15 image features ranked |
| `fertilizer_distribution.png` | Fertilizer class distribution |
| `fertilizer_confusion_matrix.png` | Fertilizer predictions matrix |

---

## 3. Data Flow

![Data Flow](diagrams/03_data_flow.png)

**Request lifecycle**:
1. User inputs data via sliders/forms/image upload
2. React validates and sends POST to Flask API
3. Flask extracts features from input
4. ML model runs `predict()` + `predict_proba()`
5. Results saved to MySQL database
6. JSON response returned to frontend
7. React renders animated results

---

## 4. Disease Detection — Feature Extraction

![Feature Extraction](diagrams/04_feature_extraction.png)

Every uploaded leaf image goes through a **27-feature extraction pipeline**:

| Feature Group | Count | What It Measures |
|--------------|-------|-----------------|
| RGB Channel Stats | 15 | Mean, std, median, min, max for R, G, B |
| Color Ratios | 4 | % green, brown, yellow, white pixels |
| Color Entropy | 1 | Shannon entropy of color distribution |
| Texture Features | 3 | Edge density, patch contrast, uniformity |
| HSV Stats | 4 | Hue mean/std, saturation, brightness |

**No hardcoded values** — every prediction comes from the trained ML model processing these 27 real features.

---

## 5. Technology Stack

![Tech Stack](diagrams/05_tech_stack.png)

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18, Vite, React Router | UI, routing, SPA |
| **Styling** | Vanilla CSS | Glassmorphism dark theme |
| **Backend** | Flask, Flask-JWT-Extended, Flask-CORS | REST API, auth |
| **ML** | scikit-learn, NumPy, Pandas, Matplotlib | Models, data, EDA |
| **Image** | Pillow (PIL) | Image processing |
| **Database** | MySQL, mysql-connector-python | Data persistence |
| **Auth** | bcrypt, JWT | Password hashing, tokens |
| **Server** | XAMPP (MySQL) | Database hosting |

---

## 6. Database Schema

![ER Diagram](diagrams/06_er_diagram.png)

6 tables:

| Table | Purpose | Key Columns |
|-------|---------|-------------|
| `users` | User accounts | email (unique), password_hash |
| `predictions` | Crop predictions | N, P, K, temp, humid, pH, rain, result |
| `disease_detections` | Disease results | image_filename, disease, confidence |
| `fertilizer_predictions` | Fertilizer results | soil, crop, NPK, result |
| `crops` | Encyclopedia data | 22 crops with full info |
| `user_activity` | Activity log | activity_type, details |

---

## 7. API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login → JWT token |
| GET | `/api/auth/profile` | Get profile (auth required) |

### ML Predictions
| Method | Endpoint | Input | Output |
|--------|----------|-------|--------|
| POST | `/api/predict/crop` | 7 soil/weather values | Top 3 crops + confidence |
| POST | `/api/predict/fertilizer` | 8 soil/crop values | Fertilizer + tips |
| POST | `/api/predict/disease` | Image file | Disease + top 3 + treatment |
| POST | `/api/predict/disease/manual` | 7 symptom fields | Disease + top 3 + treatment |
| POST | `/api/predict/yield` | 7 farm conditions | Yield + revenue + factors |
| POST | `/api/advisory/weather` | 6 weather params | Risk score + advisories |

### Data
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/crops` | Crop encyclopedia (22 crops) |
| GET | `/api/eda/plots` | EDA visualizations list |
| GET | `/api/eda/model-results` | Model comparison data |
| GET | `/api/analytics/dashboard` | Dashboard statistics |
| GET | `/api/health` | Health check |

---

## 8. Frontend Pages

| # | Page | Route | Features |
|---|------|-------|----------|
| 1 | Landing | `/` | Hero, features, tech stack |
| 2 | Login | `/login` | JWT auth form |
| 3 | Register | `/register` | Registration form |
| 4 | Dashboard | `/dashboard` | Stats, quick actions |
| 5 | Crop Predict | `/predict` | 7 sliders → top 3 crops |
| 6 | Fertilizer | `/fertilizer` | 8-field form → recommendation |
| 7 | Disease | `/disease` | Manual input + Image upload tabs |
| 8 | Weather | `/weather` | 4 sliders → risk score + advisories |
| 9 | Yield | `/yield` | 7 inputs → yield + revenue |
| 10 | Insights | `/insights` | EDA plots + model comparison |
| 11 | Encyclopedia | `/crops` | 22 crops with search/filter |

---

## 9. Windows + XAMPP Setup

### Prerequisites
1. **XAMPP** — https://www.apachefriends.org/ (includes MySQL)
2. **Python 3.9+** — https://www.python.org/ (✅ Add to PATH)
3. **Node.js 18+** — https://nodejs.org/

### Step-by-Step

```bash
# 1. Start XAMPP → Start MySQL (port 3306, user: root, no password)

# 2. Backend setup
cd AgriSense\backend
pip install -r requirements.txt
python model\generate_data.py
python model\train_crop_model.py
python model\train_fertilizer_model.py
python model\train_disease_model.py
python app.py

# 3. Frontend setup (new terminal)
cd AgriSense\frontend
npm install
npm run dev
```

### Access
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:5001
- **MySQL**: localhost:3306 (via XAMPP)

### Custom Port (if needed)
```bash
set DB_PORT=3307
set DB_PASSWORD=mypassword
python app.py
```

---

## 10. File Structure

```
AgriSense/
├── docs/
│   ├── technical_audit.md          ← This file
│   ├── phase1_report.md            ← Academic report
│   ├── generate_diagrams.py        ← Diagram generator
│   ├── diagrams/                   ← 7 architecture diagrams
│   └── screenshots/                ← UI + EDA screenshots
├── backend/
│   ├── app.py                      ← Flask API (1295 lines)
│   ├── config.py                   ← Cross-platform config
│   ├── requirements.txt
│   ├── db/schema.sql               ← MySQL schema
│   ├── data/crop_info.json         ← 22 crops data
│   ├── model/
│   │   ├── train_crop_model.py
│   │   ├── train_fertilizer_model.py
│   │   ├── train_disease_model.py
│   │   ├── generate_data.py
│   │   ├── saved/*.pkl             ← Trained models
│   │   └── plots/*.png             ← 12 EDA plots
│   └── uploads/                    ← User-uploaded images
├── frontend/
│   ├── src/
│   │   ├── App.jsx                 ← Router (11 routes)
│   │   ├── index.css               ← Design system
│   │   ├── pages/                  ← 10 page components
│   │   ├── components/Navbar.jsx
│   │   ├── hooks/useAuth.jsx
│   │   └── utils/api.js
│   ├── package.json
│   └── vite.config.js
└── README.md
```

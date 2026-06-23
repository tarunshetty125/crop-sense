# 🌾 CropSense — ML-Powered Crop Intelligence Platform

A full-stack **Data Science** project using **Python + ML + React + MySQL**.  
Cross-platform: works on **Windows**, **macOS**, and **Linux**.

---

## Features

| Module | ML Model | Accuracy | Description |
|--------|----------|----------|-------------|
| 🌾 **Crop Recommendation** | Random Forest (best of 5) | **98.41%** | Predict best crop from soil/climate data |
| 🧪 **Fertilizer Advisor** | Decision Tree | **99.50%** | Recommend fertilizer based on conditions |
| 🦠 **Disease Detection** | Random Forest (27 image features) | **99.00%** | Detect plant diseases from leaf images |
| 🌦️ **Weather Advisory** | Rule Engine | — | Risk scoring + farming advisories |
| 📊 **Yield Estimator** | Factor Model | — | Yield + revenue estimation |

**11 Pages**: Landing • Login • Register • Dashboard • Crop Prediction • Fertilizer • Disease Detection • Weather Advisory • Yield Estimator • EDA Insights • Crop Encyclopedia

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | React 18 + Vite + Vanilla CSS (Glassmorphism dark theme) |
| **Backend** | Python 3.9+ + Flask + REST API |
| **ML** | scikit-learn, NumPy, Pandas, Matplotlib, Pillow |
| **Database** | MySQL 8+ (via XAMPP or standalone) |
| **Auth** | JWT (Flask-JWT-Extended) + bcrypt |

---

## Setup Guide

### Prerequisites

| Software | Download | Notes |
|----------|----------|-------|
| **Python 3.9+** | https://www.python.org/downloads/ | ✅ Check "Add Python to PATH" on Windows |
| **Node.js 18+** | https://nodejs.org/ | LTS version recommended |
| **MySQL 8+** | Via XAMPP or standalone | See database setup below |

---

### Step 1: Database Setup (XAMPP Recommended)

#### Option A: XAMPP (Recommended for Windows)
1. Download & install **XAMPP** from https://www.apachefriends.org/
2. Open **XAMPP Control Panel**
3. Click **Start** next to **MySQL**
4. ✅ Done! MySQL runs on `localhost:3306` with user `root` and no password

> XAMPP's default settings match CropSense's `config.py` — **no configuration needed**.

#### Option B: Standalone MySQL
```bash
# If using standalone MySQL, set credentials via environment variables:

# macOS / Linux
export DB_PASSWORD=yourpassword
export DB_PORT=3306

# Windows CMD
set DB_PASSWORD=yourpassword
set DB_PORT=3306

# Windows PowerShell
$env:DB_PASSWORD="yourpassword"
$env:DB_PORT="3306"
```

---

### Step 2: Backend Setup (with Virtual Environment)

Using a **Python virtual environment (venv)** is highly recommended to isolate project dependencies and avoid conflicts with system packages.

#### Windows (CMD / PowerShell)

```cmd
cd backend

:: Create virtual environment
python -m venv venv

:: Activate it (CMD)
venv\Scripts\activate

:: OR Activate it (PowerShell)
.\venv\Scripts\Activate.ps1

:: Install dependencies
pip install -r requirements.txt
```

> **PowerShell Note**: If you get a script execution error, run this first:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

#### macOS / Linux

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Verify venv is active
You should see `(venv)` at the start of your terminal prompt:
```
(venv) C:\Users\YourName\Desktop\AgriSense\backend>     # Windows
(venv) ~/Desktop/AgriSense/backend$                      # macOS/Linux
```

> **Deactivate** when done: just type `deactivate`

---

### Step 3: Generate Data & Train ML Models

```bash
# Make sure venv is activated!

# Generate synthetic datasets
python model/generate_data.py

# Train all 3 ML models
python model/train_crop_model.py
python model/train_fertilizer_model.py
python model/train_disease_model.py
```

**Windows** — use backslashes:
```cmd
python model\generate_data.py
python model\train_crop_model.py
python model\train_fertilizer_model.py
python model\train_disease_model.py
```

You should see accuracy results printed for each model.

---

### Step 4: Start Backend Server

```bash
# Make sure venv is activated and you're in the backend/ folder
python app.py
```

Backend runs at: **http://localhost:5001**

You should see:
```
🌾 CropSense Backend Starting...
✅ Database initialized
🤖 Loading ML models...
   ✅ Crop recommendation model loaded
   ✅ Fertilizer recommendation model loaded
   ✅ Disease detection model loaded
🚀 Server running at http://localhost:5001
```

---

### Step 5: Frontend Setup (New Terminal)

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: **http://localhost:5173**

---

### Quick Start Summary

```bash
# Terminal 1 — Backend
cd backend
python -m venv venv               # Create venv (first time only)
source venv/bin/activate           # macOS/Linux
# venv\Scripts\activate            # Windows CMD
pip install -r requirements.txt    # First time only
python app.py

# Terminal 2 — Frontend
cd frontend
npm install                        # First time only
npm run dev
```

---

## Project Structure

```
AgriSense/
├── backend/
│   ├── app.py                    # Flask API server (1295 lines, 15+ endpoints)
│   ├── config.py                 # Cross-platform config (XAMPP-ready)
│   ├── requirements.txt          # Python dependencies
│   ├── venv/                     # Virtual environment (created by you)
│   ├── db/
│   │   └── schema.sql            # MySQL schema (6 tables)
│   ├── data/
│   │   └── crop_info.json        # 22 crops encyclopedia data
│   ├── model/
│   │   ├── train_crop_model.py   # 5-model comparison (RF, SVM, KNN, DT, LR)
│   │   ├── train_fertilizer_model.py
│   │   ├── train_disease_model.py  # 27-feature image pipeline
│   │   ├── generate_data.py
│   │   ├── saved/                # Trained .pkl models
│   │   └── plots/                # 12 EDA visualizations
│   └── uploads/                  # User-uploaded disease images
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx               # Router (11 routes)
│       ├── index.css             # Design system (glassmorphism)
│       ├── pages/                # 10 page components
│       ├── components/           # Navbar
│       ├── hooks/                # Auth context (JWT)
│       └── utils/                # API helpers
├── docs/
│   ├── technical_audit.md        # Complete technical documentation
│   ├── phase1_report.md          # Phase 1 academic report
│   ├── diagrams/                 # 13 diagrams (architecture, DFD, UML)
│   └── screenshots/              # UI screenshots + EDA plots
├── review/
│   ├── CropSense_Phase1_PPT.pptx # Review 1 — PPT presentation
│   └── CropSense_Review2.ipynb   # Review 2 — Jupyter Notebook (full ML pipeline)
└── README.md
```

---

## ML Model Accuracies

### Crop Recommendation (5 models compared)

| # | Model | Accuracy | Selected? |
|---|-------|----------|-----------|
| 1 | **Random Forest** | **98.41%** | ✅ Best |
| 2 | SVM | 97.27% | |
| 3 | Decision Tree | 97.05% | |
| 4 | KNN | 96.59% | |
| 5 | Logistic Regression | 95.23% | |

### Other Models

| Model | Algorithm | Accuracy |
|-------|----------|----------|
| Fertilizer Advisor | Decision Tree | **99.50%** |
| Disease Detection | Random Forest (27 features) | **99.00%** |

---

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST | `/api/auth/register` | Register user |
| POST | `/api/auth/login` | Login → JWT token |
| GET | `/api/auth/profile` | Get user profile |
| POST | `/api/predict/crop` | Crop recommendation (7 features) |
| POST | `/api/predict/fertilizer` | Fertilizer recommendation (8 features) |
| POST | `/api/predict/disease` | Disease detection (image upload) |
| POST | `/api/predict/disease/manual` | Disease detection (symptom form) |
| POST | `/api/predict/yield` | Yield estimation (7 inputs) |
| POST | `/api/advisory/weather` | Weather risk advisory (6 params) |
| GET | `/api/crops` | Crop encyclopedia (22 crops) |
| GET | `/api/eda/plots` | EDA visualization list |
| GET | `/api/eda/model-results` | Model comparison data |
| GET | `/api/analytics/dashboard` | Dashboard statistics |
| GET | `/api/health` | Health check |

---

## Documentation

| Document | Location | Contents |
|----------|----------|----------|
| **Technical Audit** | `docs/technical_audit.md` | Architecture, ML pipeline, API docs |
| **Phase 1 Report** | `docs/phase1_report.md` | Title, problem statement, lit survey, accuracy |
| **Diagrams** | `docs/diagrams/` | 13 diagrams (architecture, DFD, use case, sequence, activity, class) |
| **Screenshots** | `docs/screenshots/` | UI screenshots + EDA plots |

---

## Review Materials

| Review | File | How to Use |
|--------|------|------------|
| **Review 1** | `review/CropSense_Phase1_PPT.pptx` | Open in PowerPoint / Google Slides |
| **Review 2** | `review/CropSense_Review2.ipynb` | Run with `jupyter notebook review/CropSense_Review2.ipynb` |

### Running the Jupyter Notebook

```bash
# From project root (make sure venv is activated)
pip install jupyter
jupyter notebook review/CropSense_Review2.ipynb
```

Then click **Cell → Run All** to execute all 27 code cells.

The notebook covers: Data Loading → EDA → Preprocessing → 5-Model Training → Model Comparison → Fertilizer Model → Disease Detection (27-feature pipeline) → Live Predictions → Results Summary.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Activate venv: `source venv/bin/activate` or `venv\Scripts\activate` |
| Port 5000 busy (macOS) | We use port **5001** by default |
| MySQL connection refused | Start MySQL in XAMPP Control Panel |
| PowerShell script error | Run: `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` |
| XAMPP MySQL different port | Set: `set DB_PORT=3307` before running `python app.py` |
| `npm: command not found` | Install Node.js from https://nodejs.org/ |

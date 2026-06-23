"""
CropSense — Application Configuration
Cross-platform compatible (macOS / Windows / Linux)

Supports MySQL installations:
  - XAMPP (Windows/macOS/Linux) — default port 3306, user 'root', no password
  - MySQL Server (standalone)
  - MAMP, WAMP, etc.

Override via environment variables if needed.
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database (works with XAMPP default settings out of the box)
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_PORT = int(os.environ.get('DB_PORT', '3306'))  # XAMPP default: 3306
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', '')    # XAMPP default: empty
DB_NAME = os.environ.get('DB_NAME', 'cropsense')

# JWT
JWT_SECRET_KEY = os.environ.get('JWT_SECRET', 'cropsense-secret-key-change-in-production')

# Model paths (cross-platform with os.path.join)
MODEL_DIR = os.path.join(BASE_DIR, 'model', 'saved')
PLOTS_DIR = os.path.join(BASE_DIR, 'model', 'plots')
DATA_DIR = os.path.join(BASE_DIR, 'data')
UPLOAD_DIR = os.path.join(BASE_DIR, 'uploads')

# Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)

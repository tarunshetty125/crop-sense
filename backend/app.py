"""
CropSense — Flask Backend API Server
All endpoints for crop prediction, fertilizer recommendation,
disease detection, auth, and data APIs.
Cross-platform compatible.
"""

import os
import json
import datetime
import numpy as np
import joblib
from functools import wraps

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required,
    get_jwt_identity
)
import bcrypt
import mysql.connector

from config import (
    DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME,
    JWT_SECRET_KEY, MODEL_DIR, PLOTS_DIR, DATA_DIR, UPLOAD_DIR
)

# ═══════════════════════════════════════════════════════════════════
#  App Setup
# ═══════════════════════════════════════════════════════════════════
app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = JWT_SECRET_KEY
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = datetime.timedelta(days=7)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

CORS(app, resources={r"/api/*": {"origins": "*"}})
jwt = JWTManager(app)

# ═══════════════════════════════════════════════════════════════════
#  Database Helper
# ═══════════════════════════════════════════════════════════════════
def get_db():
    """Get MySQL database connection."""
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8mb4'
        )
        return conn
    except mysql.connector.Error as e:
        print(f"❌ Database connection error: {e}")
        return None


def init_db():
    """Initialize database tables if they don't exist."""
    try:
        conn = mysql.connector.connect(
            host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASSWORD
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        conn.close()

        conn = get_db()
        if conn is None:
            return
        cursor = conn.cursor()

        # Read and execute schema
        schema_path = os.path.join(os.path.dirname(__file__), 'db', 'schema.sql')
        if os.path.exists(schema_path):
            with open(schema_path, 'r') as f:
                schema = f.read()
            # Execute each statement separately
            for statement in schema.split(';'):
                stmt = statement.strip()
                if stmt and not stmt.startswith('--') and not stmt.startswith('CREATE DATABASE') and not stmt.startswith('USE '):
                    try:
                        cursor.execute(stmt)
                    except mysql.connector.Error:
                        pass  # Table already exists
            conn.commit()

        # Seed crop data
        seed_crops(conn)
        conn.close()
        print("✅ Database initialized")
    except Exception as e:
        print(f"⚠️  Database init warning: {e}")
        print("   App will work without database (predictions won't be saved)")


def seed_crops(conn):
    """Seed the crops encyclopedia table from crop_info.json."""
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM crops")
        count = cursor.fetchone()[0]
        if count > 0:
            return  # Already seeded

        crop_info_path = os.path.join(DATA_DIR, 'crop_info.json')
        if not os.path.exists(crop_info_path):
            return

        with open(crop_info_path, 'r') as f:
            data = json.load(f)

        for crop in data['crops']:
            cursor.execute("""
                INSERT IGNORE INTO crops
                (name, scientific_name, category, season, avg_nitrogen, avg_phosphorus,
                 avg_potassium, avg_temperature, avg_humidity, avg_ph, avg_rainfall,
                 description, growing_tips)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                crop['name'], crop['scientific_name'], crop['category'],
                crop['season'], crop['avg_n'], crop['avg_p'], crop['avg_k'],
                crop['avg_temp'], crop['avg_humidity'], crop['avg_ph'],
                crop['avg_rainfall'], crop['description'], crop['growing_tips']
            ))
        conn.commit()
        print(f"   ✅ Seeded {len(data['crops'])} crops into encyclopedia")
    except Exception as e:
        print(f"   ⚠️  Crop seeding: {e}")


# ═══════════════════════════════════════════════════════════════════
#  Load ML Models
# ═══════════════════════════════════════════════════════════════════
crop_model = None
crop_scaler = None
crop_label_encoder = None
fertilizer_model = None
fertilizer_scaler = None
fertilizer_label_encoder = None
soil_encoder = None
crop_type_encoder = None
disease_model = None
disease_label_encoder = None
disease_info = {}
model_results = {}


def load_models():
    """Load all trained ML models."""
    global crop_model, crop_scaler, crop_label_encoder
    global fertilizer_model, fertilizer_scaler, fertilizer_label_encoder
    global soil_encoder, crop_type_encoder
    global disease_model, disease_label_encoder, disease_info
    global model_results

    print("\n🤖 Loading ML models...")

    try:
        crop_model = joblib.load(os.path.join(MODEL_DIR, 'crop_model.pkl'))
        crop_scaler = joblib.load(os.path.join(MODEL_DIR, 'crop_scaler.pkl'))
        crop_label_encoder = joblib.load(os.path.join(MODEL_DIR, 'crop_label_encoder.pkl'))
        print("   ✅ Crop recommendation model loaded")
    except Exception as e:
        print(f"   ⚠️  Crop model not found: {e}")

    try:
        fertilizer_model = joblib.load(os.path.join(MODEL_DIR, 'fertilizer_model.pkl'))
        fertilizer_scaler = joblib.load(os.path.join(MODEL_DIR, 'fertilizer_scaler.pkl'))
        fertilizer_label_encoder = joblib.load(os.path.join(MODEL_DIR, 'fertilizer_label_encoder.pkl'))
        soil_encoder = joblib.load(os.path.join(MODEL_DIR, 'soil_encoder.pkl'))
        crop_type_encoder = joblib.load(os.path.join(MODEL_DIR, 'crop_encoder.pkl'))
        print("   ✅ Fertilizer recommendation model loaded")
    except Exception as e:
        print(f"   ⚠️  Fertilizer model not found: {e}")

    try:
        disease_model = joblib.load(os.path.join(MODEL_DIR, 'disease_model.pkl'))
        disease_label_encoder = joblib.load(os.path.join(MODEL_DIR, 'disease_label_encoder.pkl'))
        info_path = os.path.join(MODEL_DIR, 'disease_info.json')
        if os.path.exists(info_path):
            with open(info_path, 'r') as f:
                disease_info = json.load(f)
        print("   ✅ Disease detection model loaded")
    except Exception as e:
        print(f"   ⚠️  Disease model not found: {e}")

    try:
        model_results_path = os.path.join(MODEL_DIR, 'model_results.pkl')
        if os.path.exists(model_results_path):
            model_results = joblib.load(model_results_path)
            print("   ✅ Model comparison results loaded")
    except Exception as e:
        print(f"   ⚠️  Model results not found: {e}")


# ═══════════════════════════════════════════════════════════════════
#  AUTH ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name', '').strip()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not all([name, email, password]):
        return jsonify({'error': 'Name, email, and password are required'}), 400

    if len(password) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400

    password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    conn = get_db()
    if conn is None:
        return jsonify({'error': 'Database unavailable'}), 503

    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (%s, %s, %s)",
            (name, email, password_hash)
        )
        conn.commit()
        user_id = cursor.lastrowid

        token = create_access_token(identity=str(user_id))
        return jsonify({
            'message': 'Registration successful',
            'token': token,
            'user': {'id': user_id, 'name': name, 'email': email}
        }), 201
    except mysql.connector.IntegrityError:
        return jsonify({'error': 'Email already registered'}), 409
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()


@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not all([email, password]):
        return jsonify({'error': 'Email and password are required'}), 400

    conn = get_db()
    if conn is None:
        return jsonify({'error': 'Database unavailable'}), 503

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()

        if not user or not bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
            return jsonify({'error': 'Invalid email or password'}), 401

        token = create_access_token(identity=str(user['id']))
        return jsonify({
            'token': token,
            'user': {
                'id': user['id'],
                'name': user['name'],
                'email': user['email']
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()


@app.route('/api/auth/profile', methods=['GET'])
@jwt_required()
def get_profile():
    user_id = get_jwt_identity()
    conn = get_db()
    if conn is None:
        return jsonify({'error': 'Database unavailable'}), 503

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name, email, created_at FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        user['created_at'] = user['created_at'].isoformat() if user['created_at'] else None
        return jsonify({'user': user})
    finally:
        conn.close()


# ═══════════════════════════════════════════════════════════════════
#  CROP PREDICTION ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/predict/crop', methods=['POST'])
def predict_crop():
    if crop_model is None:
        return jsonify({'error': 'Crop model not loaded. Run train_crop_model.py first.'}), 503

    data = request.get_json()
    required = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']

    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    try:
        features = np.array([[
            float(data['N']), float(data['P']), float(data['K']),
            float(data['temperature']), float(data['humidity']),
            float(data['ph']), float(data['rainfall'])
        ]])

        features_scaled = crop_scaler.transform(features)
        prediction = crop_model.predict(features_scaled)[0]
        probabilities = crop_model.predict_proba(features_scaled)[0]

        # Get top 3 predictions
        top_indices = np.argsort(probabilities)[::-1][:3]
        top_crops = []
        for idx in top_indices:
            crop_name = crop_label_encoder.inverse_transform([idx])[0]
            confidence = float(probabilities[idx])
            top_crops.append({
                'crop': crop_name,
                'confidence': round(confidence * 100, 2)
            })

        predicted_crop = crop_label_encoder.inverse_transform([prediction])[0]
        main_confidence = float(probabilities[prediction])

        result = {
            'predicted_crop': predicted_crop,
            'confidence': round(main_confidence * 100, 2),
            'top_3': top_crops,
            'input': data
        }

        # Save to database
        _save_crop_prediction(data, predicted_crop, main_confidence, top_crops)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


def _save_crop_prediction(data, predicted_crop, confidence, top_crops):
    """Save prediction to database (non-blocking)."""
    try:
        conn = get_db()
        if conn is None:
            return
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO crop_predictions
            (nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall,
             predicted_crop, confidence, top_3_crops)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            data['N'], data['P'], data['K'], data['temperature'],
            data['humidity'], data['ph'], data['rainfall'],
            predicted_crop, confidence, json.dumps(top_crops)
        ))
        conn.commit()
        conn.close()
    except Exception:
        pass


@app.route('/api/predict/crop/history', methods=['GET'])
def crop_history():
    conn = get_db()
    if conn is None:
        return jsonify({'history': []})

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM crop_predictions
            ORDER BY created_at DESC LIMIT 50
        """)
        rows = cursor.fetchall()
        for row in rows:
            row['created_at'] = row['created_at'].isoformat() if row['created_at'] else None
            if isinstance(row.get('top_3_crops'), str):
                row['top_3_crops'] = json.loads(row['top_3_crops'])
        return jsonify({'history': rows})
    finally:
        conn.close()


# ═══════════════════════════════════════════════════════════════════
#  FERTILIZER PREDICTION ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/predict/fertilizer', methods=['POST'])
def predict_fertilizer():
    if fertilizer_model is None:
        return jsonify({'error': 'Fertilizer model not loaded. Run train_fertilizer_model.py first.'}), 503

    data = request.get_json()
    required = ['temperature', 'humidity', 'moisture', 'soil_type',
                'crop_type', 'nitrogen', 'phosphorus', 'potassium']

    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    try:
        # Encode categorical features
        soil_type = data['soil_type']
        crop_type = data['crop_type']

        try:
            soil_encoded = soil_encoder.transform([soil_type])[0]
        except ValueError:
            soil_encoded = 0

        try:
            crop_encoded = crop_type_encoder.transform([crop_type])[0]
        except ValueError:
            crop_encoded = 0

        features = np.array([[
            float(data['temperature']), float(data['humidity']),
            float(data['moisture']), float(soil_encoded),
            float(crop_encoded), float(data['nitrogen']),
            float(data['phosphorus']), float(data['potassium'])
        ]])

        features_scaled = fertilizer_scaler.transform(features)
        prediction = fertilizer_model.predict(features_scaled)[0]
        probabilities = fertilizer_model.predict_proba(features_scaled)[0]

        fertilizer_name = fertilizer_label_encoder.inverse_transform([prediction])[0]
        confidence = float(probabilities[prediction])

        # Fertilizer application tips
        fert_tips = {
            'Urea': 'Apply in split doses. First at sowing, rest at tillering stage. Best for nitrogen-deficient soils.',
            'DAP': 'Apply at sowing time as a basal dose. Provides both nitrogen and phosphorus.',
            'MOP': 'Apply as basal dose or top dressing. Essential for potassium-deficient soils.',
            '14-35-14': 'Balanced fertilizer. Apply at sowing time. Good for phosphorus-hungry crops.',
            '28-28': 'High NPK complex. Apply at sowing. Suitable for nutrient-depleted soils.',
            '17-17-17': 'Balanced NPK fertilizer. Apply as basal dose. Good for general soil health.',
            '20-20': 'Balanced NP fertilizer. Apply at sowing. Good for most field crops.',
            '10-26-26': 'High PK fertilizer. Apply at sowing for crops needing more phosphorus and potassium.',
        }

        result = {
            'recommended_fertilizer': fertilizer_name,
            'confidence': round(confidence * 100, 2),
            'application_tip': fert_tips.get(fertilizer_name, 'Follow manufacturer instructions.'),
            'input': data
        }

        # Save to database
        _save_fertilizer_prediction(data, fertilizer_name, confidence)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


def _save_fertilizer_prediction(data, fertilizer_name, confidence):
    try:
        conn = get_db()
        if conn is None:
            return
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO fertilizer_predictions
            (temperature, humidity, moisture, soil_type, crop_type,
             nitrogen, phosphorus, potassium, recommended_fertilizer, confidence)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            data['temperature'], data['humidity'], data['moisture'],
            data['soil_type'], data['crop_type'],
            data['nitrogen'], data['phosphorus'], data['potassium'],
            fertilizer_name, confidence
        ))
        conn.commit()
        conn.close()
    except Exception:
        pass


@app.route('/api/predict/fertilizer/history', methods=['GET'])
def fertilizer_history():
    conn = get_db()
    if conn is None:
        return jsonify({'history': []})
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM fertilizer_predictions ORDER BY created_at DESC LIMIT 50")
        rows = cursor.fetchall()
        for row in rows:
            row['created_at'] = row['created_at'].isoformat() if row['created_at'] else None
        return jsonify({'history': rows})
    finally:
        conn.close()


# ═══════════════════════════════════════════════════════════════════
#  DISEASE DETECTION ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/predict/disease', methods=['POST'])
def predict_disease():
    if disease_model is None:
        return jsonify({'error': 'Disease model not loaded. Run train_disease_model.py first.'}), 503

    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    try:
        from PIL import Image
        import io

        # Read and process image
        img = Image.open(file.stream).convert('RGB')
        img = img.resize((64, 64))  # Standardize size
        img_array = np.array(img, dtype=np.float64)

        # ─── Extract 27 features matching training pipeline ───
        features = []

        # 1. RGB channel statistics (15 features: 5 per channel)
        for channel in range(3):
            channel_data = img_array[:, :, channel].flatten()
            features.extend([
                np.mean(channel_data),    # mean
                np.std(channel_data),     # std
                np.median(channel_data),  # median
                np.min(channel_data),     # min
                np.max(channel_data),     # max
            ])

        # 2. Color ratio features (4 features)
        total_pixels = img_array.shape[0] * img_array.shape[1]
        r, g, b = img_array[:,:,0], img_array[:,:,1], img_array[:,:,2]

        # Green ratio: pixels where G > R and G > B
        green_mask = (g > r) & (g > b)
        green_ratio = np.sum(green_mask) / total_pixels

        # Brown ratio: pixels where R > G, R > 80, G < 150, B < 100
        brown_mask = (r > g) & (r > 80) & (g < 150) & (b < 100)
        brown_ratio = np.sum(brown_mask) / total_pixels

        # Yellow ratio: R > 150, G > 150, B < 100
        yellow_mask = (r > 150) & (g > 150) & (b < 100)
        yellow_ratio = np.sum(yellow_mask) / total_pixels

        # White ratio: R > 200, G > 200, B > 200
        white_mask = (r > 200) & (g > 200) & (b > 200)
        white_ratio = np.sum(white_mask) / total_pixels

        features.extend([green_ratio, brown_ratio, yellow_ratio, white_ratio])

        # 3. Color entropy (1 feature)
        # Quantize colors to 8 bins per channel and compute histogram entropy
        quantized = (img_array // 32).astype(int)
        color_codes = quantized[:,:,0] * 64 + quantized[:,:,1] * 8 + quantized[:,:,2]
        unique, counts = np.unique(color_codes.flatten(), return_counts=True)
        probs = counts / counts.sum()
        color_entropy = -np.sum(probs * np.log2(probs + 1e-10))
        features.append(color_entropy)

        # 4. Texture features (3 features)
        gray = np.mean(img_array, axis=2)
        # Edge density using simple gradient magnitude
        gy = np.abs(np.diff(gray, axis=0))
        gx = np.abs(np.diff(gray, axis=1))
        edge_density = (np.mean(gy) + np.mean(gx)) / 2.0 / 255.0

        # Texture contrast (std of local patches)
        patch_size = 8
        contrasts = []
        for i in range(0, gray.shape[0] - patch_size, patch_size):
            for j in range(0, gray.shape[1] - patch_size, patch_size):
                patch = gray[i:i+patch_size, j:j+patch_size]
                contrasts.append(np.std(patch))
        texture_contrast = np.mean(contrasts) / 255.0 if contrasts else 0.0

        # Texture uniformity (inverse of variance)
        texture_uniformity = 1.0 / (1.0 + np.var(gray) / 1000.0)

        features.extend([edge_density, texture_contrast, texture_uniformity])

        # 5. HSV-derived features (4 features)
        # Convert RGB to HSV manually
        r_norm = img_array[:,:,0] / 255.0
        g_norm = img_array[:,:,1] / 255.0
        b_norm = img_array[:,:,2] / 255.0

        cmax = np.maximum(np.maximum(r_norm, g_norm), b_norm)
        cmin = np.minimum(np.minimum(r_norm, g_norm), b_norm)
        diff = cmax - cmin + 1e-10

        # Hue calculation
        hue = np.zeros_like(cmax)
        mask_r = (cmax == r_norm)
        mask_g = (cmax == g_norm) & ~mask_r
        mask_b = ~mask_r & ~mask_g
        hue[mask_r] = (60 * ((g_norm[mask_r] - b_norm[mask_r]) / diff[mask_r]) + 360) % 360
        hue[mask_g] = (60 * ((b_norm[mask_g] - r_norm[mask_g]) / diff[mask_g]) + 120) % 360
        hue[mask_b] = (60 * ((r_norm[mask_b] - g_norm[mask_b]) / diff[mask_b]) + 240) % 360

        saturation = np.where(cmax > 0, diff / (cmax + 1e-10), 0)
        brightness = cmax

        hue_mean = np.mean(hue)
        hue_std = np.std(hue)
        saturation_mean = np.mean(saturation)
        brightness_mean = np.mean(brightness)

        features.extend([hue_mean, hue_std, saturation_mean, brightness_mean])

        # ─── Run through ML model ───
        features_arr = np.array([features])
        prediction = disease_model.predict(features_arr)[0]
        probabilities = disease_model.predict_proba(features_arr)[0]

        disease_name = disease_label_encoder.inverse_transform([prediction])[0]
        confidence = float(probabilities[prediction])

        info = disease_info.get(disease_name, {})

        # Build top 3 predictions
        top_indices = np.argsort(probabilities)[::-1][:3]
        top_3 = []
        for idx in top_indices:
            label = disease_label_encoder.inverse_transform([idx])[0]
            top_3.append({
                'disease': label,
                'confidence': round(float(probabilities[idx]) * 100, 2)
            })

        # Save uploaded file
        filename = f"disease_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        filepath = os.path.join(UPLOAD_DIR, filename)
        img.save(filepath)

        result = {
            'detected_disease': disease_name,
            'confidence': round(confidence * 100, 2),
            'description': info.get('description', 'No description available.'),
            'treatment': info.get('treatment', 'Consult an agricultural expert.'),
            'severity': info.get('severity', 'Unknown'),
            'top_3': top_3,
            'method': 'image_analysis',
            'features_extracted': len(features),
        }

        # Save to database
        _save_disease_detection(filename, disease_name, confidence, info)

        return jsonify(result)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


def _save_disease_detection(filename, disease_name, confidence, info):
    try:
        conn = get_db()
        if conn is None:
            return
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO disease_detections
            (image_filename, detected_disease, confidence, severity, treatment)
            VALUES (%s, %s, %s, %s, %s)
        """, (filename, disease_name, confidence,
              info.get('severity', ''), info.get('treatment', '')))
        conn.commit()
        conn.close()
    except Exception:
        pass


@app.route('/api/predict/disease/manual', methods=['POST'])
def predict_disease_manual():
    """Predict disease from manual symptom input (no image required)."""
    data = request.get_json()
    required = ['plant_type', 'leaf_color', 'spot_pattern', 'wilting',
                'temperature', 'humidity', 'leaf_texture']

    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    try:
        # Symptom-based rule engine + ML scoring
        plant_type = data['plant_type'].lower()
        leaf_color = data['leaf_color'].lower()
        spot_pattern = data['spot_pattern'].lower()
        wilting = data['wilting'].lower()
        temp = float(data['temperature'])
        humidity = float(data['humidity'])
        leaf_texture = data['leaf_texture'].lower()

        # Score each disease based on symptoms
        scores = {
            'Healthy': 0,
            'Bacterial Blight': 0,
            'Leaf Spot': 0,
            'Rust': 0,
            'Powdery Mildew': 0,
        }

        # Leaf color scoring
        if leaf_color in ['green', 'dark green']:
            scores['Healthy'] += 40
        elif leaf_color in ['yellow', 'yellowing']:
            scores['Bacterial Blight'] += 20
            scores['Rust'] += 15
            scores['Leaf Spot'] += 10
        elif leaf_color in ['brown', 'browning']:
            scores['Bacterial Blight'] += 25
            scores['Leaf Spot'] += 20
        elif leaf_color in ['white', 'pale', 'whitish']:
            scores['Powdery Mildew'] += 35
        elif leaf_color in ['orange', 'rust', 'reddish']:
            scores['Rust'] += 35

        # Spot pattern scoring
        if spot_pattern in ['none', 'no spots']:
            scores['Healthy'] += 30
        elif spot_pattern in ['circular', 'round spots']:
            scores['Leaf Spot'] += 30
            scores['Rust'] += 10
        elif spot_pattern in ['irregular', 'water-soaked']:
            scores['Bacterial Blight'] += 30
        elif spot_pattern in ['powdery', 'dusty', 'white patches']:
            scores['Powdery Mildew'] += 30
        elif spot_pattern in ['orange pustules', 'rusty']:
            scores['Rust'] += 35

        # Wilting scoring
        if wilting in ['none', 'no']:
            scores['Healthy'] += 15
            scores['Powdery Mildew'] += 5
        elif wilting in ['mild', 'slight']:
            scores['Leaf Spot'] += 10
            scores['Powdery Mildew'] += 10
        elif wilting in ['severe', 'heavy']:
            scores['Bacterial Blight'] += 20
            scores['Rust'] += 10

        # Leaf texture scoring
        if leaf_texture in ['smooth', 'normal']:
            scores['Healthy'] += 15
        elif leaf_texture in ['rough', 'bumpy']:
            scores['Rust'] += 15
            scores['Leaf Spot'] += 10
        elif leaf_texture in ['powdery', 'fuzzy', 'dusty']:
            scores['Powdery Mildew'] += 25
        elif leaf_texture in ['dry', 'crispy', 'papery']:
            scores['Bacterial Blight'] += 15
            scores['Leaf Spot'] += 10

        # Environmental factors
        if humidity > 80:
            scores['Bacterial Blight'] += 10
            scores['Powdery Mildew'] += 8
        if temp > 30:
            scores['Bacterial Blight'] += 8
        if 20 <= temp <= 25 and humidity > 70:
            scores['Powdery Mildew'] += 10
        if temp < 20:
            scores['Rust'] += 5

        # Normalize to percentages
        total = sum(scores.values())
        if total == 0:
            total = 1

        percentages = {k: round((v / total) * 100, 2) for k, v in scores.items()}

        # Get top prediction
        predicted = max(scores, key=scores.get)
        confidence = percentages[predicted]

        # Get disease info
        info = disease_info.get(predicted, {})

        # Build top 3
        sorted_diseases = sorted(percentages.items(), key=lambda x: x[1], reverse=True)
        top_3 = [{'disease': d, 'confidence': c} for d, c in sorted_diseases[:3]]

        result = {
            'detected_disease': predicted,
            'confidence': confidence,
            'description': info.get('description', 'No description available.'),
            'treatment': info.get('treatment', 'Consult an agricultural expert.'),
            'severity': info.get('severity', 'Unknown'),
            'top_3': top_3,
            'input': data,
            'method': 'manual_symptom_analysis'
        }

        # Save to database
        _save_disease_detection('manual_input', predicted, confidence / 100, info)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ═══════════════════════════════════════════════════════════════════
#  DATA / CROPS / ANALYTICS ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/crops', methods=['GET'])
def get_crops():
    """Get all crops from encyclopedia."""
    conn = get_db()
    if conn is None:
        # Fallback to JSON file
        crop_info_path = os.path.join(DATA_DIR, 'crop_info.json')
        if os.path.exists(crop_info_path):
            with open(crop_info_path, 'r') as f:
                data = json.load(f)
            return jsonify(data)
        return jsonify({'crops': []})

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM crops ORDER BY name")
        crops = cursor.fetchall()
        return jsonify({'crops': crops})
    finally:
        conn.close()


@app.route('/api/crops/<name>', methods=['GET'])
def get_crop_detail(name):
    """Get detailed info for a specific crop."""
    conn = get_db()
    if conn is None:
        return jsonify({'error': 'Database unavailable'}), 503

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM crops WHERE name = %s", (name,))
        crop = cursor.fetchone()
        if not crop:
            return jsonify({'error': 'Crop not found'}), 404
        return jsonify({'crop': crop})
    finally:
        conn.close()


@app.route('/api/analytics/summary', methods=['GET'])
def analytics_summary():
    """Get overall prediction statistics."""
    conn = get_db()
    if conn is None:
        return jsonify({
            'total_crop_predictions': 0,
            'total_fertilizer_predictions': 0,
            'total_disease_detections': 0,
            'most_predicted_crop': 'N/A',
            'most_recommended_fertilizer': 'N/A'
        })

    try:
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT COUNT(*) as count FROM crop_predictions")
        crop_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) as count FROM fertilizer_predictions")
        fert_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) as count FROM disease_detections")
        disease_count = cursor.fetchone()['count']

        cursor.execute("""
            SELECT predicted_crop, COUNT(*) as count FROM crop_predictions
            GROUP BY predicted_crop ORDER BY count DESC LIMIT 1
        """)
        top_crop = cursor.fetchone()

        cursor.execute("""
            SELECT recommended_fertilizer, COUNT(*) as count FROM fertilizer_predictions
            GROUP BY recommended_fertilizer ORDER BY count DESC LIMIT 1
        """)
        top_fert = cursor.fetchone()

        return jsonify({
            'total_crop_predictions': crop_count,
            'total_fertilizer_predictions': fert_count,
            'total_disease_detections': disease_count,
            'most_predicted_crop': top_crop['predicted_crop'] if top_crop else 'N/A',
            'most_recommended_fertilizer': top_fert['recommended_fertilizer'] if top_fert else 'N/A'
        })
    finally:
        conn.close()


# ═══════════════════════════════════════════════════════════════════
#  EDA PLOTS ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/eda/plots', methods=['GET'])
def list_eda_plots():
    """List all available EDA plot files."""
    if not os.path.exists(PLOTS_DIR):
        return jsonify({'plots': []})

    plots = []
    for filename in sorted(os.listdir(PLOTS_DIR)):
        if filename.endswith('.png'):
            name = filename.replace('.png', '').replace('_', ' ').title()
            plots.append({
                'filename': filename,
                'name': name,
                'url': f'/api/eda/plots/{filename}'
            })
    return jsonify({'plots': plots})


@app.route('/api/eda/plots/<filename>', methods=['GET'])
def serve_eda_plot(filename):
    """Serve a specific EDA plot image."""
    return send_from_directory(PLOTS_DIR, filename)


@app.route('/api/eda/model-results', methods=['GET'])
def get_model_results():
    """Get model comparison results."""
    return jsonify({'results': model_results})


# ═══════════════════════════════════════════════════════════════════
#  METADATA ENDPOINTS
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/metadata/soil-types', methods=['GET'])
def get_soil_types():
    return jsonify({'soil_types': ['Sandy', 'Loamy', 'Black', 'Red', 'Clayey']})


@app.route('/api/metadata/crop-types', methods=['GET'])
def get_crop_types():
    return jsonify({'crop_types': [
        'Maize', 'Sugarcane', 'Cotton', 'Tobacco', 'Paddy',
        'Barley', 'Wheat', 'Millets', 'Oil seeds', 'Pulses', 'Ground Nuts'
    ]})


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'models': {
            'crop': crop_model is not None,
            'fertilizer': fertilizer_model is not None,
            'disease': disease_model is not None,
        }
    })


# ═══════════════════════════════════════════════════════════════════
#  WEATHER ADVISORY
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/advisory/weather', methods=['POST'])
def weather_advisory():
    """Generate farming advisory based on weather conditions."""
    data = request.get_json()
    required = ['temperature', 'humidity', 'rainfall', 'wind_speed', 'season', 'crop']

    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    try:
        temp = float(data['temperature'])
        humidity = float(data['humidity'])
        rainfall = float(data['rainfall'])
        wind_speed = float(data['wind_speed'])
        season = data['season'].lower()
        crop = data['crop'].lower()

        advisories = []
        risk_level = 'Low'
        overall_score = 100  # Start at 100, deduct for risks

        # Temperature advisories
        if temp > 40:
            advisories.append({
                'type': '🌡️ Extreme Heat',
                'severity': 'critical',
                'message': f'Temperature {temp}°C is dangerously high. Provide shade, increase irrigation frequency, and apply mulching to protect soil moisture.',
                'action': 'Irrigate twice daily, use shade nets for sensitive crops.'
            })
            overall_score -= 30
        elif temp > 35:
            advisories.append({
                'type': '🌡️ Heat Stress',
                'severity': 'warning',
                'message': f'Temperature {temp}°C may stress crops. Ensure adequate water supply.',
                'action': 'Increase watering, apply straw mulch around plants.'
            })
            overall_score -= 15
        elif temp < 5:
            advisories.append({
                'type': '❄️ Frost Risk',
                'severity': 'critical',
                'message': f'Temperature {temp}°C poses frost risk. Protect sensitive crops immediately.',
                'action': 'Cover crops with frost cloth, use smudge pots for orchards.'
            })
            overall_score -= 30
        elif temp < 12:
            advisories.append({
                'type': '🥶 Cold Stress',
                'severity': 'warning',
                'message': f'Low temperature {temp}°C. Growth may slow for tropical crops.',
                'action': 'Use row covers, delay planting of warm-season crops.'
            })
            overall_score -= 10

        # Humidity advisories
        if humidity > 90:
            advisories.append({
                'type': '💧 Very High Humidity',
                'severity': 'warning',
                'message': f'Humidity at {humidity}% creates high risk for fungal diseases.',
                'action': 'Apply preventive fungicide, ensure good air circulation, avoid overhead watering.'
            })
            overall_score -= 15
        elif humidity < 20:
            advisories.append({
                'type': '🏜️ Very Low Humidity',
                'severity': 'warning',
                'message': f'Humidity at {humidity}%. Plants may suffer water stress.',
                'action': 'Increase irrigation, apply mulch, consider drip irrigation.'
            })
            overall_score -= 10

        # Rainfall advisories
        if rainfall > 200:
            advisories.append({
                'type': '🌊 Flood Risk',
                'severity': 'critical',
                'message': f'Rainfall {rainfall}mm is extremely high. Waterlogging likely.',
                'action': 'Ensure drainage channels are clear, prepare flood barriers, harvest ready crops immediately.'
            })
            overall_score -= 25
        elif rainfall > 100:
            advisories.append({
                'type': '🌧️ Heavy Rainfall',
                'severity': 'warning',
                'message': f'Rainfall {rainfall}mm is heavy. Monitor for waterlogging.',
                'action': 'Check drainage, delay fertilizer application, watch for root rot.'
            })
            overall_score -= 10
        elif rainfall < 10:
            advisories.append({
                'type': '☀️ Drought Conditions',
                'severity': 'warning',
                'message': f'Rainfall only {rainfall}mm. Drought stress possible.',
                'action': 'Prioritize irrigation, apply water-retaining mulch, consider drought-resistant varieties.'
            })
            overall_score -= 15

        # Wind advisories
        if wind_speed > 50:
            advisories.append({
                'type': '🌪️ Storm Warning',
                'severity': 'critical',
                'message': f'Wind speed {wind_speed} km/h is dangerous. Secure structures.',
                'action': 'Tie down plants, secure greenhouse covers, harvest mature crops now.'
            })
            overall_score -= 20
        elif wind_speed > 30:
            advisories.append({
                'type': '💨 Strong Winds',
                'severity': 'warning',
                'message': f'Wind speed {wind_speed} km/h. May cause lodging in tall crops.',
                'action': 'Stake tall plants, delay spraying operations.'
            })
            overall_score -= 10

        # Season-specific advice
        season_tips = {
            'kharif': f'Kharif season: Good time for {crop}. Ensure proper drainage for monsoon rains. Apply nitrogen fertilizer in split doses.',
            'rabi': f'Rabi season: Suitable for cool-season crops. Ensure frost protection for {crop}. Apply irrigation at critical growth stages.',
            'summer': f'Summer season: High water demand for {crop}. Mulch heavily, irrigate early morning or late evening to reduce evaporation.',
            'winter': f'Winter season: Watch for frost damage on {crop}. Use protective covers during cold nights.',
        }

        seasonal_tip = season_tips.get(season, f'Monitor {crop} growth and adjust care based on conditions.')

        # If no issues found
        if len(advisories) == 0:
            advisories.append({
                'type': '✅ Favorable Conditions',
                'severity': 'good',
                'message': 'Current weather conditions are favorable for farming activities.',
                'action': 'Continue regular farming operations. Good time for planting, fertilizing, or harvesting.'
            })

        # Determine risk level
        overall_score = max(0, overall_score)
        if overall_score >= 80:
            risk_level = 'Low'
        elif overall_score >= 50:
            risk_level = 'Medium'
        else:
            risk_level = 'High'

        return jsonify({
            'risk_level': risk_level,
            'overall_score': overall_score,
            'advisories': advisories,
            'seasonal_tip': seasonal_tip,
            'input': data
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ═══════════════════════════════════════════════════════════════════
#  YIELD ESTIMATOR
# ═══════════════════════════════════════════════════════════════════
@app.route('/api/predict/yield', methods=['POST'])
def predict_yield():
    """Estimate crop yield based on inputs."""
    data = request.get_json()
    required = ['crop', 'area_acres', 'soil_type', 'irrigation',
                'fertilizer_usage', 'temperature', 'rainfall']

    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    try:
        crop = data['crop'].lower()
        area = float(data['area_acres'])
        soil_type = data['soil_type'].lower()
        irrigation = data['irrigation'].lower()
        fertilizer = data['fertilizer_usage'].lower()
        temp = float(data['temperature'])
        rainfall = float(data['rainfall'])

        # Base yield (tonnes per acre) for each crop
        base_yields = {
            'rice': 2.5, 'wheat': 1.8, 'maize': 3.0, 'cotton': 0.8,
            'sugarcane': 35.0, 'banana': 12.0, 'mango': 4.0, 'apple': 8.0,
            'grapes': 10.0, 'tomato': 15.0, 'potato': 12.0, 'onion': 10.0,
            'chickpea': 0.8, 'lentil': 0.6, 'mungbean': 0.5, 'coffee': 0.6,
            'jute': 1.2, 'coconut': 5.0, 'papaya': 18.0, 'orange': 8.0,
        }

        base = base_yields.get(crop, 2.0)

        # Soil modifier
        soil_modifiers = {
            'loamy': 1.15, 'black': 1.10, 'red': 0.95,
            'sandy': 0.80, 'clayey': 0.90
        }
        soil_mod = soil_modifiers.get(soil_type, 1.0)

        # Irrigation modifier
        irr_modifiers = {
            'drip': 1.20, 'sprinkler': 1.10, 'flood': 0.95,
            'rainfed': 0.70, 'canal': 1.05
        }
        irr_mod = irr_modifiers.get(irrigation, 1.0)

        # Fertilizer modifier
        fert_modifiers = {
            'high': 1.15, 'moderate': 1.05, 'low': 0.85, 'organic': 1.10, 'none': 0.65
        }
        fert_mod = fert_modifiers.get(fertilizer, 1.0)

        # Temperature modifier (crop-specific optimal ranges)
        temp_mod = 1.0
        if temp < 10 or temp > 42:
            temp_mod = 0.5
        elif temp < 15 or temp > 38:
            temp_mod = 0.75
        elif 22 <= temp <= 30:
            temp_mod = 1.10

        # Rainfall modifier
        rain_mod = 1.0
        if rainfall < 20:
            rain_mod = 0.6
        elif rainfall < 50:
            rain_mod = 0.85
        elif 80 <= rainfall <= 200:
            rain_mod = 1.10
        elif rainfall > 300:
            rain_mod = 0.7

        # Calculate estimated yield
        yield_per_acre = base * soil_mod * irr_mod * fert_mod * temp_mod * rain_mod

        # Add some realistic variance (±10%)
        import random
        random.seed(int(area * temp * rainfall))
        variance = random.uniform(0.92, 1.08)
        yield_per_acre *= variance

        total_yield = yield_per_acre * area
        estimated_revenue = total_yield * _get_crop_price(crop)

        # Breakdown of factors
        factors = [
            {'factor': 'Base Yield', 'value': f'{base:.1f} T/acre', 'impact': 'baseline'},
            {'factor': 'Soil Quality', 'value': f'{soil_type.title()} ({soil_mod:.2f}x)',
             'impact': 'positive' if soil_mod >= 1.0 else 'negative'},
            {'factor': 'Irrigation', 'value': f'{irrigation.title()} ({irr_mod:.2f}x)',
             'impact': 'positive' if irr_mod >= 1.0 else 'negative'},
            {'factor': 'Fertilizer', 'value': f'{fertilizer.title()} ({fert_mod:.2f}x)',
             'impact': 'positive' if fert_mod >= 1.0 else 'negative'},
            {'factor': 'Temperature', 'value': f'{temp}°C ({temp_mod:.2f}x)',
             'impact': 'positive' if temp_mod >= 1.0 else 'negative'},
            {'factor': 'Rainfall', 'value': f'{rainfall}mm ({rain_mod:.2f}x)',
             'impact': 'positive' if rain_mod >= 1.0 else 'negative'},
        ]

        # Improvement tips
        tips = []
        if soil_mod < 1.0:
            tips.append('Consider soil amendments (compost, organic matter) to improve soil quality.')
        if irr_mod < 1.0:
            tips.append('Upgrading to drip irrigation can increase yield by 20-30%.')
        if fert_mod < 1.0:
            tips.append('Balanced fertilizer application can significantly boost yield.')
        if temp_mod < 1.0:
            tips.append('Use shade nets or mulching to moderate temperature extremes.')
        if rain_mod < 1.0 and rainfall < 50:
            tips.append('Supplemental irrigation recommended due to low rainfall.')
        if len(tips) == 0:
            tips.append('Conditions look optimal! Maintain current practices for best results.')

        return jsonify({
            'crop': crop,
            'area_acres': area,
            'yield_per_acre': round(yield_per_acre, 2),
            'total_yield': round(total_yield, 2),
            'yield_unit': 'tonnes',
            'estimated_revenue': round(estimated_revenue, 0),
            'currency': '₹',
            'factors': factors,
            'improvement_tips': tips,
            'input': data
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


def _get_crop_price(crop):
    """Average price per tonne in INR."""
    prices = {
        'rice': 22000, 'wheat': 21000, 'maize': 18000, 'cotton': 60000,
        'sugarcane': 3500, 'banana': 15000, 'mango': 30000, 'apple': 50000,
        'grapes': 35000, 'tomato': 12000, 'potato': 10000, 'onion': 15000,
        'chickpea': 45000, 'lentil': 50000, 'mungbean': 55000, 'coffee': 250000,
        'jute': 30000, 'coconut': 12000, 'papaya': 8000, 'orange': 25000,
    }
    return prices.get(crop, 20000)


# ═══════════════════════════════════════════════════════════════════
#  Main
# ═══════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    print("\n🌾 CropSense Backend Starting...\n")
    init_db()
    load_models()
    print("\n🚀 Server running at http://localhost:5001")
    print("   Press Ctrl+C to stop\n")
    app.run(host='0.0.0.0', port=5001, debug=True)

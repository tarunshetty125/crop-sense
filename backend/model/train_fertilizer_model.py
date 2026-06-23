"""
CropSense — Fertilizer Recommendation Model Training
Uses Decision Tree Classifier to recommend fertilizers
based on soil conditions and crop type.
"""

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, ConfusionMatrixDisplay

warnings.filterwarnings('ignore')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
PLOTS_DIR = os.path.join(BASE_DIR, 'plots')
SAVED_DIR = os.path.join(BASE_DIR, 'saved')
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(SAVED_DIR, exist_ok=True)

plt.style.use('seaborn-v0_8-darkgrid')

print("=" * 60)
print("  🧪 CropSense — Fertilizer Recommendation Training")
print("=" * 60)

# ─── 1. Generate Synthetic Fertilizer Dataset ─────────────────────
print("\n📂 Generating fertilizer dataset...")

np.random.seed(42)

SOIL_TYPES = ['Sandy', 'Loamy', 'Black', 'Red', 'Clayey']
CROP_TYPES = ['Maize', 'Sugarcane', 'Cotton', 'Tobacco', 'Paddy',
              'Barley', 'Wheat', 'Millets', 'Oil seeds', 'Pulses', 'Ground Nuts']

FERTILIZERS = {
    'Urea':      {'n_high': True,  'p_low': True,  'k_low': True},
    'DAP':       {'n_low': True,   'p_high': True, 'k_low': True},
    'MOP':       {'n_low': True,   'p_low': True,  'k_high': True},
    '14-35-14':  {'n_mid': True,   'p_high': True, 'k_mid': True},
    '28-28':     {'n_high': True,  'p_high': True, 'k_low': True},
    '17-17-17':  {'n_mid': True,   'p_mid': True,  'k_mid': True},
    '20-20':     {'n_mid': True,   'p_mid': True,  'k_low': True},
    '10-26-26':  {'n_low': True,   'p_high': True, 'k_high': True},
}

rows = []
for _ in range(2000):
    temp = round(np.random.uniform(15, 45), 1)
    humidity = round(np.random.uniform(20, 100), 1)
    moisture = round(np.random.uniform(20, 80), 1)
    soil_type = np.random.choice(SOIL_TYPES)
    crop_type = np.random.choice(CROP_TYPES)
    
    nitrogen = round(np.random.uniform(0, 140), 0)
    phosphorus = round(np.random.uniform(0, 145), 0)
    potassium = round(np.random.uniform(0, 205), 0)
    
    # Rule-based fertilizer selection
    if nitrogen > 80 and phosphorus < 40 and potassium < 40:
        fert = 'Urea'
    elif nitrogen < 40 and phosphorus > 80 and potassium < 40:
        fert = 'DAP'
    elif nitrogen < 40 and phosphorus < 40 and potassium > 100:
        fert = 'MOP'
    elif nitrogen > 60 and phosphorus > 60:
        fert = '28-28'
    elif phosphorus > 60 and potassium > 60:
        fert = '10-26-26'
    elif 30 <= nitrogen <= 80 and 30 <= phosphorus <= 80 and 30 <= potassium <= 80:
        fert = '17-17-17'
    elif phosphorus > 60:
        fert = '14-35-14'
    else:
        fert = '20-20'
    
    rows.append({
        'temperature': temp,
        'humidity': humidity,
        'moisture': moisture,
        'soil_type': soil_type,
        'crop_type': crop_type,
        'nitrogen': nitrogen,
        'phosphorus': phosphorus,
        'potassium': potassium,
        'fertilizer': fert
    })

df = pd.DataFrame(rows)
csv_path = os.path.join(DATA_DIR, 'Fertilizer_data.csv')
df.to_csv(csv_path, index=False)
print(f"   Shape: {df.shape}")
print(f"   Fertilizer classes: {df['fertilizer'].nunique()}")
print(f"   Distribution:\n{df['fertilizer'].value_counts().to_string()}")

# ─── 2. EDA ───────────────────────────────────────────────────────
print("\n📊 Generating EDA plots...")

fig, ax = plt.subplots(figsize=(10, 6))
df['fertilizer'].value_counts().sort_values().plot(
    kind='barh', color='#22c55e', edgecolor='white', ax=ax)
ax.set_title('Fertilizer Class Distribution', fontsize=16, fontweight='bold')
ax.set_xlabel('Count')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'fertilizer_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ fertilizer_distribution.png")

# ─── 3. Prepare Data ─────────────────────────────────────────────
print("\n🔧 Preparing data...")

le_soil = LabelEncoder()
le_crop = LabelEncoder()
le_fert = LabelEncoder()

df['soil_encoded'] = le_soil.fit_transform(df['soil_type'])
df['crop_encoded'] = le_crop.fit_transform(df['crop_type'])
y_encoded = le_fert.fit_transform(df['fertilizer'])

feature_cols = ['temperature', 'humidity', 'moisture', 'soil_encoded',
                'crop_encoded', 'nitrogen', 'phosphorus', 'potassium']
X = df[feature_cols].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)
print(f"   Train: {X_train.shape[0]}, Test: {X_test.shape[0]}")

# ─── 4. Train Model ──────────────────────────────────────────────
print("\n🤖 Training Decision Tree model...")
model = DecisionTreeClassifier(random_state=42, max_depth=15)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
cv_scores = cross_val_score(model, X_scaled, y_encoded, cv=5)

print(f"   Accuracy: {acc:.4f}")
print(f"   CV Score: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

# ─── 5. Confusion Matrix ─────────────────────────────────────────
cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots(figsize=(10, 8))
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=le_fert.classes_)
disp.plot(ax=ax, cmap='Greens', values_format='d')
ax.set_title('Fertilizer Model — Confusion Matrix', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'fertilizer_confusion_matrix.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ fertilizer_confusion_matrix.png")

# ─── 6. Classification Report ────────────────────────────────────
print(f"\n📋 Classification Report:")
print(classification_report(y_test, y_pred, target_names=le_fert.classes_))

# ─── 7. Save Model Artifacts ─────────────────────────────────────
print("💾 Saving model artifacts...")
joblib.dump(model, os.path.join(SAVED_DIR, 'fertilizer_model.pkl'))
joblib.dump(scaler, os.path.join(SAVED_DIR, 'fertilizer_scaler.pkl'))
joblib.dump(le_fert, os.path.join(SAVED_DIR, 'fertilizer_label_encoder.pkl'))
joblib.dump(le_soil, os.path.join(SAVED_DIR, 'soil_encoder.pkl'))
joblib.dump(le_crop, os.path.join(SAVED_DIR, 'crop_encoder.pkl'))

print(f"   ✅ All artifacts saved to {SAVED_DIR}/")

print("\n" + "=" * 60)
print("  ✅ Fertilizer Model Training Complete!")
print("=" * 60)
print(f"  Accuracy: {acc:.4f}")
print(f"  Classes:  {len(le_fert.classes_)}")
print()

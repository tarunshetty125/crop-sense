"""
CropSense — Plant Disease Detection Model Training
Uses color/texture feature extraction + Random Forest for classification.
Features are designed to match what gets extracted from real uploaded images.

Classes: Healthy, Bacterial Blight, Leaf Spot, Rust, Powdery Mildew
"""

import os
import warnings
import numpy as np
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, ConfusionMatrixDisplay)
from sklearn.preprocessing import LabelEncoder

warnings.filterwarnings('ignore')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVED_DIR = os.path.join(BASE_DIR, 'saved')
PLOTS_DIR = os.path.join(BASE_DIR, 'plots')
os.makedirs(SAVED_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)

print("=" * 60)
print("  🦠 CropSense — Plant Disease Detection Training")
print("=" * 60)

# ─── 1. Feature Design ─────────────────────────────────────────
# Features extracted from a 64x64 image: 15 color stats + 12 texture stats = 27 features
# For each RGB channel: mean, std, median, min, max (15 features)
# Additional: green_ratio, brown_ratio, yellow_ratio, white_ratio,
#             color_entropy, edge_density, texture_contrast, texture_uniformity,
#             hue_mean, hue_std, saturation_mean, brightness_mean (12 features)
# Total: 27 features

N_FEATURES = 27
SAMPLES_PER_CLASS = 300
DISEASES = ['Healthy', 'Bacterial Blight', 'Leaf Spot', 'Rust', 'Powdery Mildew']

print(f"\n📂 Generating training dataset with {N_FEATURES} image-matched features...")
np.random.seed(42)


def generate_disease_samples(disease, n_samples):
    """Generate synthetic samples that match real image feature distributions."""
    samples = []

    for _ in range(n_samples):
        f = []

        if disease == 'Healthy':
            # R channel: moderate (leaves are green, lower red)
            f.extend([np.random.normal(85, 15),     # R mean
                      np.random.normal(25, 5),       # R std
                      np.random.normal(82, 15),      # R median
                      np.random.normal(20, 10),      # R min
                      np.random.normal(180, 20)])     # R max
            # G channel: high (healthy green)
            f.extend([np.random.normal(145, 15),     # G mean
                      np.random.normal(30, 5),       # G std
                      np.random.normal(148, 15),     # G median
                      np.random.normal(50, 15),      # G min
                      np.random.normal(230, 15)])     # G max
            # B channel: moderate
            f.extend([np.random.normal(65, 15),      # B mean
                      np.random.normal(20, 5),       # B std
                      np.random.normal(62, 15),      # B median
                      np.random.normal(15, 8),       # B min
                      np.random.normal(150, 20)])     # B max
            # Derived features
            f.extend([np.random.normal(0.7, 0.08),   # green_ratio (high)
                      np.random.normal(0.1, 0.05),   # brown_ratio (low)
                      np.random.normal(0.05, 0.03),  # yellow_ratio (low)
                      np.random.normal(0.02, 0.02),  # white_ratio (low)
                      np.random.normal(5.5, 0.5),    # color_entropy
                      np.random.normal(0.15, 0.05),  # edge_density (smooth)
                      np.random.normal(0.3, 0.08),   # texture_contrast
                      np.random.normal(0.7, 0.08),   # texture_uniformity (smooth)
                      np.random.normal(60, 15),      # hue_mean (green hue)
                      np.random.normal(15, 5),       # hue_std
                      np.random.normal(0.55, 0.1),   # saturation_mean
                      np.random.normal(0.5, 0.1)])    # brightness_mean

        elif disease == 'Bacterial Blight':
            # Brown/yellow patches with water-soaked lesions
            f.extend([np.random.normal(140, 20),     # R mean (higher, browning)
                      np.random.normal(40, 8),       # R std (high variance)
                      np.random.normal(135, 20),     # R median
                      np.random.normal(30, 12),      # R min
                      np.random.normal(220, 15)])     # R max
            f.extend([np.random.normal(110, 18),     # G mean (reduced green)
                      np.random.normal(38, 7),       # G std
                      np.random.normal(108, 18),     # G median
                      np.random.normal(25, 12),      # G min
                      np.random.normal(200, 15)])     # G max
            f.extend([np.random.normal(55, 18),      # B mean
                      np.random.normal(28, 6),       # B std
                      np.random.normal(50, 18),      # B median
                      np.random.normal(10, 8),       # B min
                      np.random.normal(140, 20)])     # B max
            f.extend([np.random.normal(0.35, 0.1),   # green_ratio (reduced)
                      np.random.normal(0.45, 0.1),   # brown_ratio (high)
                      np.random.normal(0.2, 0.08),   # yellow_ratio
                      np.random.normal(0.03, 0.02),  # white_ratio
                      np.random.normal(6.2, 0.6),    # color_entropy (high)
                      np.random.normal(0.35, 0.08),  # edge_density (irregular)
                      np.random.normal(0.55, 0.1),   # texture_contrast (rough)
                      np.random.normal(0.4, 0.1),    # texture_uniformity (patchy)
                      np.random.normal(30, 15),      # hue_mean (yellow-brown)
                      np.random.normal(25, 8),       # hue_std (varied)
                      np.random.normal(0.4, 0.12),   # saturation_mean
                      np.random.normal(0.45, 0.12)])  # brightness_mean

        elif disease == 'Leaf Spot':
            # Circular dark spots on green background
            f.extend([np.random.normal(105, 18),     # R mean
                      np.random.normal(35, 7),       # R std (high, spots)
                      np.random.normal(100, 18),     # R median
                      np.random.normal(15, 10),      # R min (dark spots)
                      np.random.normal(195, 18)])     # R max
            f.extend([np.random.normal(120, 18),     # G mean
                      np.random.normal(35, 7),       # G std
                      np.random.normal(118, 18),     # G median
                      np.random.normal(20, 10),      # G min
                      np.random.normal(210, 15)])     # G max
            f.extend([np.random.normal(55, 15),      # B mean
                      np.random.normal(25, 6),       # B std
                      np.random.normal(52, 15),      # B median
                      np.random.normal(8, 6),        # B min
                      np.random.normal(135, 18)])     # B max
            f.extend([np.random.normal(0.45, 0.1),   # green_ratio (moderate)
                      np.random.normal(0.3, 0.08),   # brown_ratio (spots)
                      np.random.normal(0.08, 0.04),  # yellow_ratio
                      np.random.normal(0.02, 0.02),  # white_ratio
                      np.random.normal(6.0, 0.5),    # color_entropy
                      np.random.normal(0.40, 0.08),  # edge_density (spots create edges)
                      np.random.normal(0.60, 0.1),   # texture_contrast (spots)
                      np.random.normal(0.35, 0.1),   # texture_uniformity (low, spotted)
                      np.random.normal(45, 15),      # hue_mean
                      np.random.normal(22, 7),       # hue_std
                      np.random.normal(0.45, 0.1),   # saturation_mean
                      np.random.normal(0.42, 0.1)])   # brightness_mean

        elif disease == 'Rust':
            # Orange/rust colored pustules
            f.extend([np.random.normal(160, 18),     # R mean (high, orange)
                      np.random.normal(35, 7),       # R std
                      np.random.normal(155, 18),     # R median
                      np.random.normal(45, 15),      # R min
                      np.random.normal(235, 12)])     # R max
            f.extend([np.random.normal(100, 18),     # G mean (lower green)
                      np.random.normal(30, 6),       # G std
                      np.random.normal(98, 18),      # G median
                      np.random.normal(30, 12),      # G min
                      np.random.normal(185, 18)])     # G max
            f.extend([np.random.normal(45, 15),      # B mean (low blue)
                      np.random.normal(22, 5),       # B std
                      np.random.normal(42, 15),      # B median
                      np.random.normal(8, 6),        # B min
                      np.random.normal(120, 18)])     # B max
            f.extend([np.random.normal(0.3, 0.08),   # green_ratio (low)
                      np.random.normal(0.25, 0.08),  # brown_ratio
                      np.random.normal(0.15, 0.06),  # yellow_ratio
                      np.random.normal(0.02, 0.02),  # white_ratio
                      np.random.normal(5.8, 0.5),    # color_entropy
                      np.random.normal(0.30, 0.07),  # edge_density
                      np.random.normal(0.50, 0.1),   # texture_contrast
                      np.random.normal(0.45, 0.1),   # texture_uniformity
                      np.random.normal(20, 10),      # hue_mean (orange hue)
                      np.random.normal(18, 6),       # hue_std
                      np.random.normal(0.6, 0.1),    # saturation_mean (vivid)
                      np.random.normal(0.5, 0.1)])    # brightness_mean

        elif disease == 'Powdery Mildew':
            # White powdery coating
            f.extend([np.random.normal(165, 18),     # R mean (high, whitish)
                      np.random.normal(30, 6),       # R std
                      np.random.normal(162, 18),     # R median
                      np.random.normal(60, 15),      # R min
                      np.random.normal(245, 8)])      # R max
            f.extend([np.random.normal(160, 18),     # G mean (high, whitish)
                      np.random.normal(28, 6),       # G std
                      np.random.normal(158, 18),     # G median
                      np.random.normal(55, 15),      # G min
                      np.random.normal(240, 8)])      # G max
            f.extend([np.random.normal(155, 18),     # B mean (high, whitish)
                      np.random.normal(28, 6),       # B std
                      np.random.normal(152, 18),     # B median
                      np.random.normal(50, 15),      # B min
                      np.random.normal(238, 8)])      # B max
            f.extend([np.random.normal(0.3, 0.08),   # green_ratio (low)
                      np.random.normal(0.08, 0.04),  # brown_ratio (low)
                      np.random.normal(0.1, 0.05),   # yellow_ratio
                      np.random.normal(0.5, 0.1),    # white_ratio (high!)
                      np.random.normal(4.5, 0.6),    # color_entropy (low, uniform)
                      np.random.normal(0.18, 0.06),  # edge_density (smooth)
                      np.random.normal(0.25, 0.08),  # texture_contrast (low)
                      np.random.normal(0.65, 0.1),   # texture_uniformity (high)
                      np.random.normal(50, 20),      # hue_mean
                      np.random.normal(10, 5),       # hue_std (low)
                      np.random.normal(0.15, 0.08),  # saturation_mean (desaturated)
                      np.random.normal(0.7, 0.1)])    # brightness_mean (bright)

        samples.append(f)

    return np.array(samples)


# Generate all samples
X_all = []
y_all = []

for disease in DISEASES:
    samples = generate_disease_samples(disease, SAMPLES_PER_CLASS)
    X_all.append(samples)
    y_all.extend([disease] * SAMPLES_PER_CLASS)

X = np.vstack(X_all)
y = np.array(y_all)

# Clip to valid ranges
X = np.clip(X, 0, 255)

le = LabelEncoder()
y_encoded = le.fit_transform(y)

print(f"   Total samples: {len(X)}")
print(f"   Features per sample: {N_FEATURES}")
print(f"   Classes: {', '.join(DISEASES)}")

# ─── 2. Train/Test Split ─────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)
print(f"\n   Train: {len(X_train)}, Test: {len(X_test)}")

# ─── 3. Train Model ──────────────────────────────────────────────
print("\n🤖 Training Random Forest model...")
model = RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1,
                               max_depth=20, min_samples_split=5)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"   Accuracy: {acc:.4f}")

print(f"\n📋 Classification Report:")
print(classification_report(y_test, y_pred, target_names=le.classes_))

# ─── 4. Disease Info ──────────────────────────────────────────────
disease_info = {
    'Healthy': {
        'description': 'The plant appears healthy with no visible signs of disease.',
        'treatment': 'Continue regular care and monitoring. Ensure proper watering and nutrition.',
        'severity': 'None'
    },
    'Bacterial Blight': {
        'description': 'Bacterial blight causes water-soaked lesions on leaves that turn brown and dry.',
        'treatment': 'Remove infected leaves, apply copper-based bactericides, improve air circulation.',
        'severity': 'High'
    },
    'Leaf Spot': {
        'description': 'Fungal leaf spots appear as circular brown or black spots on leaves.',
        'treatment': 'Apply fungicide, remove affected leaves, avoid overhead watering.',
        'severity': 'Medium'
    },
    'Rust': {
        'description': 'Rust disease shows as orange-brown pustules on leaf undersides.',
        'treatment': 'Apply sulfur-based fungicide, remove infected parts, improve plant spacing.',
        'severity': 'Medium'
    },
    'Powdery Mildew': {
        'description': 'White powdery coating on leaves and stems caused by fungal infection.',
        'treatment': 'Apply neem oil or potassium bicarbonate spray, ensure good air circulation.',
        'severity': 'Low to Medium'
    }
}

# ─── 5. Save Feature Names (for reference) ───────────────────────
feature_names = [
    'r_mean', 'r_std', 'r_median', 'r_min', 'r_max',
    'g_mean', 'g_std', 'g_median', 'g_min', 'g_max',
    'b_mean', 'b_std', 'b_median', 'b_min', 'b_max',
    'green_ratio', 'brown_ratio', 'yellow_ratio', 'white_ratio',
    'color_entropy', 'edge_density', 'texture_contrast', 'texture_uniformity',
    'hue_mean', 'hue_std', 'saturation_mean', 'brightness_mean'
]

# ─── 6. Save Artifacts ───────────────────────────────────────────
print("\n💾 Saving model artifacts...")
joblib.dump(model, os.path.join(SAVED_DIR, 'disease_model.pkl'))
joblib.dump(le, os.path.join(SAVED_DIR, 'disease_label_encoder.pkl'))

with open(os.path.join(SAVED_DIR, 'disease_info.json'), 'w') as f:
    json.dump(disease_info, f, indent=2)

with open(os.path.join(SAVED_DIR, 'disease_feature_names.json'), 'w') as f:
    json.dump(feature_names, f, indent=2)

print(f"   ✅ disease_model.pkl")
print(f"   ✅ disease_label_encoder.pkl")
print(f"   ✅ disease_info.json")
print(f"   ✅ disease_feature_names.json")

# ─── 7. Plots ────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Disease distribution
class_counts = [SAMPLES_PER_CLASS] * len(DISEASES)
axes[0].bar(DISEASES, class_counts, color='#22c55e', edgecolor='white')
axes[0].set_title('Disease Class Distribution', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Samples')
axes[0].tick_params(axis='x', rotation=30)

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=le.classes_)
disp.plot(ax=axes[1], cmap='Greens', colorbar=False)
axes[1].set_title('Confusion Matrix', fontsize=13, fontweight='bold')
axes[1].tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'disease_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ disease_distribution.png")

# Feature importance plot
importances = model.feature_importances_
sorted_idx = np.argsort(importances)[-15:]  # Top 15
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh([feature_names[i] for i in sorted_idx], importances[sorted_idx], color='#22c55e')
ax.set_title('Top 15 Feature Importances (Disease Model)', fontsize=13, fontweight='bold')
ax.set_xlabel('Importance')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'disease_feature_importance.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ disease_feature_importance.png")

print("\n" + "=" * 60)
print("  ✅ Disease Detection Model Training Complete!")
print("=" * 60)
print(f"  Accuracy: {acc:.4f}")
print(f"  Features: {N_FEATURES} (matched to image extraction)")
print(f"  Classes:  {len(DISEASES)}")
print()

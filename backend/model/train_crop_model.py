"""
CropSense — Crop Recommendation Model Training
Trains and compares 6 ML classification algorithms:
  1. Random Forest
  2. XGBoost
  3. Support Vector Machine (SVM)
  4. K-Nearest Neighbors (KNN)
  5. Decision Tree
  6. Logistic Regression

Generates EDA plots and saves the best model.
"""

import os
import sys
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    ConfusionMatrixDisplay
)

try:
    from xgboost import XGBClassifier
    HAS_XGBOOST = True
except ImportError:
    HAS_XGBOOST = False
    print("⚠️  XGBoost not installed, skipping XGBoost model")

warnings.filterwarnings('ignore')

# ─── Paths ─────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, '..', 'data', 'Crop_recommendation.csv')
PLOTS_DIR = os.path.join(BASE_DIR, 'plots')
SAVED_DIR = os.path.join(BASE_DIR, 'saved')
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(SAVED_DIR, exist_ok=True)

# ─── Style Configuration ──────────────────────────────────────────
plt.style.use('seaborn-v0_8-darkgrid')
COLORS = ['#22c55e', '#16a34a', '#4ade80', '#86efac', '#166534',
          '#15803d', '#a3e635', '#84cc16', '#65a30d', '#facc15']
sns.set_palette(COLORS)

print("=" * 60)
print("  🌾 CropSense — Crop Recommendation Model Training")
print("=" * 60)

# ─── 1. Load Data ─────────────────────────────────────────────────
print("\n📂 Loading dataset...")
if not os.path.exists(DATA_PATH):
    print("  Dataset not found. Generating synthetic data...")
    sys.path.insert(0, BASE_DIR)
    import generate_data
    
df = pd.read_csv(DATA_PATH)
print(f"   Shape: {df.shape}")
print(f"   Crops: {df['label'].nunique()}")
print(f"   Null values: {df.isnull().sum().sum()}")
print(f"\n   First 5 rows:")
print(df.head().to_string(index=False))

# ─── 2. Exploratory Data Analysis (EDA) ──────────────────────────
print("\n📊 Generating EDA plots...")

# 2a. Correlation Heatmap
fig, ax = plt.subplots(figsize=(10, 8))
numeric_cols = df.select_dtypes(include=[np.number]).columns
corr = df[numeric_cols].corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='YlGn',
            linewidths=0.5, ax=ax, square=True,
            cbar_kws={'label': 'Correlation Coefficient'})
ax.set_title('Feature Correlation Heatmap', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'correlation_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ correlation_heatmap.png")

# 2b. Feature Distributions
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
for i, feat in enumerate(features):
    ax = axes[i // 4][i % 4]
    ax.hist(df[feat], bins=30, color=COLORS[i % len(COLORS)], edgecolor='white', alpha=0.8)
    ax.set_title(feat, fontsize=14, fontweight='bold')
    ax.set_xlabel(feat)
    ax.set_ylabel('Frequency')
axes[1][3].axis('off')
fig.suptitle('Feature Distributions', fontsize=18, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'feature_distributions.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ feature_distributions.png")

# 2c. Crop Class Distribution
fig, ax = plt.subplots(figsize=(14, 6))
crop_counts = df['label'].value_counts().sort_values(ascending=True)
bars = ax.barh(crop_counts.index, crop_counts.values, color=COLORS[0], edgecolor='white')
ax.set_xlabel('Number of Samples', fontsize=12)
ax.set_title('Crop Class Distribution', fontsize=16, fontweight='bold')
for bar, val in zip(bars, crop_counts.values):
    ax.text(val + 1, bar.get_y() + bar.get_height()/2, str(val),
            va='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'crop_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ crop_distribution.png")

# 2d. Boxplots of N, P, K per Crop
fig, axes = plt.subplots(1, 3, figsize=(20, 8))
for i, nutrient in enumerate(['N', 'P', 'K']):
    sns.boxplot(data=df, x='label', y=nutrient, ax=axes[i],
                palette='Greens', fliersize=3)
    axes[i].set_title(f'{nutrient} Levels by Crop', fontsize=14, fontweight='bold')
    axes[i].tick_params(axis='x', rotation=90)
    axes[i].set_xlabel('')
fig.suptitle('Soil Nutrient Distribution by Crop', fontsize=18, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'boxplot_nutrients.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ boxplot_nutrients.png")

# 2e. Temperature vs Rainfall Scatter
fig, ax = plt.subplots(figsize=(12, 8))
crops = df['label'].unique()
for i, crop in enumerate(crops):
    subset = df[df['label'] == crop]
    ax.scatter(subset['temperature'], subset['rainfall'],
               alpha=0.6, s=30, label=crop)
ax.set_xlabel('Temperature (°C)', fontsize=12)
ax.set_ylabel('Rainfall (mm)', fontsize=12)
ax.set_title('Temperature vs Rainfall by Crop', fontsize=16, fontweight='bold')
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8, ncol=2)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'temp_vs_rainfall.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ temp_vs_rainfall.png")

# ─── 3. Prepare Data ─────────────────────────────────────────────
print("\n🔧 Preparing data...")
X = df[features].values
y = df['label'].values

le = LabelEncoder()
y_encoded = le.fit_transform(y)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)
print(f"   Train: {X_train.shape[0]} samples")
print(f"   Test:  {X_test.shape[0]} samples")

# ─── 4. Train & Compare 6 Models ─────────────────────────────────
print("\n🤖 Training models...")

models = {
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'KNN': KNeighborsClassifier(n_neighbors=5, n_jobs=-1),
    'SVM': SVC(kernel='rbf', probability=True, random_state=42),
    'Logistic Regression': LogisticRegression(max_iter=2000, random_state=42, n_jobs=-1),
}

if HAS_XGBOOST:
    models['XGBoost'] = XGBClassifier(
        n_estimators=100, random_state=42, use_label_encoder=False,
        eval_metric='mlogloss', verbosity=0
    )

results = {}
best_acc = 0
best_name = ''
best_model = None

for name, model in models.items():
    print(f"\n   📌 Training {name}...")
    model.fit(X_train, y_train)
    
    # Predict
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_scaled, y_encoded, cv=5, scoring='accuracy')
    
    results[name] = {
        'accuracy': acc,
        'cv_mean': cv_scores.mean(),
        'cv_std': cv_scores.std(),
        'y_pred': y_pred,
        'model': model
    }
    
    print(f"      Accuracy: {acc:.4f}")
    print(f"      CV Score: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
    
    if acc > best_acc:
        best_acc = acc
        best_name = name
        best_model = model

print(f"\n🏆 Best Model: {best_name} (Accuracy: {best_acc:.4f})")

# ─── 5. Model Comparison Plot ────────────────────────────────────
print("\n📊 Generating model comparison plots...")

model_names = list(results.keys())
accuracies = [results[m]['accuracy'] for m in model_names]
cv_means = [results[m]['cv_mean'] for m in model_names]
cv_stds = [results[m]['cv_std'] for m in model_names]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Test Accuracy
bars = axes[0].bar(model_names, accuracies, color=COLORS[:len(model_names)],
                    edgecolor='white', linewidth=1.5)
axes[0].set_title('Test Accuracy Comparison', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Accuracy')
axes[0].set_ylim(0, 1.1)
axes[0].tick_params(axis='x', rotation=30)
for bar, acc in zip(bars, accuracies):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                 f'{acc:.3f}', ha='center', fontweight='bold', fontsize=11)

# CV Scores
axes[1].bar(model_names, cv_means, yerr=cv_stds, color=COLORS[:len(model_names)],
            edgecolor='white', linewidth=1.5, capsize=5)
axes[1].set_title('Cross-Validation Scores (5-Fold)', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Mean CV Accuracy')
axes[1].set_ylim(0, 1.1)
axes[1].tick_params(axis='x', rotation=30)

fig.suptitle('Model Performance Comparison', fontsize=18, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'model_comparison.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ model_comparison.png")

# ─── 6. Confusion Matrix (Best Model) ────────────────────────────
y_pred_best = results[best_name]['y_pred']
cm = confusion_matrix(y_test, y_pred_best)

fig, ax = plt.subplots(figsize=(14, 12))
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=le.classes_)
disp.plot(ax=ax, cmap='Greens', values_format='d', xticks_rotation=90)
ax.set_title(f'Confusion Matrix — {best_name}', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'confusion_matrix.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ confusion_matrix.png")

# ─── 7. Feature Importance (Random Forest) ───────────────────────
rf_model = results['Random Forest']['model']
importances = rf_model.feature_importances_
indices = np.argsort(importances)[::-1]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(range(len(features)), importances[indices],
              color=COLORS[:len(features)], edgecolor='white')
ax.set_xticks(range(len(features)))
ax.set_xticklabels([features[i] for i in indices], fontsize=12)
ax.set_title('Feature Importance (Random Forest)', fontsize=16, fontweight='bold')
ax.set_ylabel('Importance Score')
for bar, imp in zip(bars, importances[indices]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005,
            f'{imp:.3f}', ha='center', fontweight='bold', fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, 'feature_importance.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ feature_importance.png")

# ─── 8. Classification Report ────────────────────────────────────
print(f"\n📋 Classification Report ({best_name}):")
print(classification_report(y_test, y_pred_best, target_names=le.classes_))

# ─── 9. Save Best Model + Artifacts ──────────────────────────────
print("\n💾 Saving model artifacts...")
joblib.dump(best_model, os.path.join(SAVED_DIR, 'crop_model.pkl'))
joblib.dump(scaler, os.path.join(SAVED_DIR, 'crop_scaler.pkl'))
joblib.dump(le, os.path.join(SAVED_DIR, 'crop_label_encoder.pkl'))

# Save all model accuracies for the frontend insights page
model_results_summary = {
    name: {
        'accuracy': float(results[name]['accuracy']),
        'cv_mean': float(results[name]['cv_mean']),
        'cv_std': float(results[name]['cv_std'])
    }
    for name in results
}
joblib.dump(model_results_summary, os.path.join(SAVED_DIR, 'model_results.pkl'))

print(f"   ✅ crop_model.pkl ({best_name})")
print(f"   ✅ crop_scaler.pkl")
print(f"   ✅ crop_label_encoder.pkl")
print(f"   ✅ model_results.pkl")

# ─── 10. Summary ─────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  ✅ Training Complete!")
print("=" * 60)
print(f"\n  Best Model:    {best_name}")
print(f"  Test Accuracy: {best_acc:.4f}")
print(f"  Crops:         {len(le.classes_)}")
print(f"  Features:      {len(features)}")
print(f"  EDA Plots:     {len(os.listdir(PLOTS_DIR))} generated")
print(f"  Saved to:      {SAVED_DIR}/")
print()

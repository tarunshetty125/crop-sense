"""
Generate Synthetic Crop Recommendation Dataset
Matches the Kaggle Crop Recommendation Dataset schema exactly.
Features: N, P, K, temperature, humidity, ph, rainfall
Target: label (22 crop types)
"""

import pandas as pd
import numpy as np
import os

np.random.seed(42)

# Define crop profiles with realistic ranges for each feature
# Format: (N_mean, N_std, P_mean, P_std, K_mean, K_std, temp_mean, temp_std,
#           humidity_mean, humidity_std, ph_mean, ph_std, rainfall_mean, rainfall_std)
CROP_PROFILES = {
    'rice':       (80, 10, 48, 8, 40, 5, 23.5, 2, 82, 5, 6.5, 0.3, 236, 30),
    'maize':      (78, 8, 48, 7, 20, 3, 22.5, 2.5, 65, 6, 6.2, 0.3, 88, 15),
    'chickpea':   (40, 8, 68, 8, 80, 5, 18, 2, 17, 3, 7.0, 0.3, 80, 12),
    'kidneybeans':(20, 4, 68, 5, 20, 3, 20, 2, 22, 3, 5.7, 0.3, 105, 15),
    'pigeonpeas': (20, 5, 68, 8, 20, 4, 27, 3, 49, 5, 5.8, 0.5, 149, 20),
    'mothbeans':  (20, 5, 48, 8, 20, 3, 28, 3, 48, 5, 6.8, 0.5, 51, 10),
    'mungbean':   (20, 4, 48, 8, 20, 3, 28, 2, 85, 3, 6.5, 0.3, 48, 8),
    'blackgram':  (40, 5, 68, 5, 20, 3, 30, 3, 65, 5, 7.0, 0.3, 68, 10),
    'lentil':     (20, 5, 68, 8, 20, 3, 24, 3, 65, 5, 6.8, 0.5, 45, 10),
    'pomegranate':(20, 4, 10, 3, 40, 5, 22, 3, 90, 3, 6.5, 0.5, 107, 15),
    'banana':     (100, 8, 75, 5, 50, 5, 27, 2, 80, 3, 6.0, 0.3, 105, 15),
    'mango':      (20, 4, 28, 5, 30, 5, 31, 2, 50, 5, 5.8, 0.3, 95, 15),
    'grapes':     (23, 5, 133, 8, 200, 5, 24, 3, 82, 3, 6.0, 0.5, 70, 10),
    'watermelon': (100, 8, 10, 3, 50, 5, 25, 2, 85, 3, 6.5, 0.3, 50, 10),
    'muskmelon':  (100, 8, 10, 3, 50, 5, 28, 2, 92, 2, 6.4, 0.3, 25, 5),
    'apple':      (20, 3, 135, 5, 200, 5, 23, 2, 92, 3, 6.0, 0.3, 113, 15),
    'orange':     (20, 3, 10, 3, 10, 3, 22, 3, 92, 3, 7.0, 0.3, 110, 15),
    'papaya':     (50, 8, 60, 5, 50, 5, 33, 3, 92, 2, 6.7, 0.3, 145, 20),
    'coconut':    (22, 4, 10, 3, 30, 5, 27, 2, 95, 2, 6.0, 0.3, 175, 25),
    'cotton':     (118, 8, 46, 5, 20, 3, 24, 3, 80, 3, 7.0, 0.3, 80, 15),
    'jute':       (78, 8, 46, 5, 40, 5, 25, 2, 80, 3, 6.7, 0.3, 175, 20),
    'coffee':     (101, 8, 28, 5, 30, 5, 25, 2, 58, 5, 6.8, 0.3, 158, 20),
}

SAMPLES_PER_CROP = 100
rows = []

for crop, params in CROP_PROFILES.items():
    (n_m, n_s, p_m, p_s, k_m, k_s, t_m, t_s,
     h_m, h_s, ph_m, ph_s, r_m, r_s) = params
    
    for _ in range(SAMPLES_PER_CROP):
        row = {
            'N': max(0, round(np.random.normal(n_m, n_s), 2)),
            'P': max(0, round(np.random.normal(p_m, p_s), 2)),
            'K': max(0, round(np.random.normal(k_m, k_s), 2)),
            'temperature': round(np.random.normal(t_m, t_s), 2),
            'humidity': round(np.clip(np.random.normal(h_m, h_s), 10, 100), 2),
            'ph': round(np.clip(np.random.normal(ph_m, ph_s), 3.5, 9.5), 2),
            'rainfall': max(10, round(np.random.normal(r_m, r_s), 2)),
            'label': crop
        }
        rows.append(row)

df = pd.DataFrame(rows)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

output_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'Crop_recommendation.csv')
os.makedirs(os.path.dirname(output_path), exist_ok=True)
df.to_csv(output_path, index=False)

print(f"✅ Generated {len(df)} samples across {df['label'].nunique()} crops")
print(f"   Saved to: {output_path}")
print(f"\n📊 Dataset shape: {df.shape}")
print(f"\n🌾 Crops: {', '.join(sorted(df['label'].unique()))}")
print(f"\n📈 Feature statistics:")
print(df.describe().round(2))

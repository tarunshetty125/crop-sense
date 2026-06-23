"""
CropSense — Generate Architecture & Flow Diagrams as PNG images
Saves to docs/diagrams/
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
import os

SAVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams')
os.makedirs(SAVE_DIR, exist_ok=True)

# Color palette
BG = '#0a1612'
CARD_GREEN = '#14532d'
CARD_DARK = '#111f17'
GREEN = '#22c55e'
GREEN_LIGHT = '#86efac'
GREEN_MED = '#4ade80'
TEXT = '#ecfdf5'
TEXT_DIM = '#a7f3d0'
AMBER = '#fbbf24'
RED = '#ef4444'
BLUE = '#60a5fa'
PURPLE = '#c084fc'

def save(fig, name):
    fig.savefig(os.path.join(SAVE_DIR, name), dpi=200, bbox_inches='tight',
                facecolor=BG, edgecolor='none')
    plt.close(fig)
    print(f"  ✅ {name}")


# ═══════════════════════════════════════════════════════════════
#  1. System Architecture Diagram
# ═══════════════════════════════════════════════════════════════
def draw_system_architecture():
    fig, ax = plt.subplots(1, 1, figsize=(16, 10), facecolor=BG)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.set_facecolor(BG)
    ax.axis('off')

    # Title
    ax.text(8, 9.5, '🌾 CropSense — System Architecture', fontsize=20, fontweight='bold',
            color=GREEN_LIGHT, ha='center', va='center')

    # Frontend box
    frontend = FancyBboxPatch((0.5, 5.5), 4.5, 3.5, boxstyle="round,pad=0.3",
                               facecolor='#0d2818', edgecolor=GREEN, linewidth=2)
    ax.add_patch(frontend)
    ax.text(2.75, 8.7, '🖥️ FRONTEND', fontsize=13, fontweight='bold', color=GREEN_LIGHT, ha='center')
    ax.text(2.75, 8.3, 'React + Vite', fontsize=9, color=TEXT_DIM, ha='center')

    pages = ['Landing', 'Dashboard', 'Crop Predict', 'Fertilizer',
             'Disease', 'Weather', 'Yield', 'Insights', 'Encyclopedia']
    for i, p in enumerate(pages):
        row, col = divmod(i, 3)
        x = 1.0 + col * 1.5
        y = 7.6 - row * 0.7
        rect = FancyBboxPatch((x - 0.55, y - 0.22), 1.1, 0.44, boxstyle="round,pad=0.08",
                               facecolor=CARD_GREEN, edgecolor='#22c55e50', linewidth=1)
        ax.add_patch(rect)
        ax.text(x, y, p, fontsize=7, color=TEXT, ha='center', va='center')

    # API box
    api = FancyBboxPatch((6, 5.5), 4, 3.5, boxstyle="round,pad=0.3",
                          facecolor='#0d2818', edgecolor=AMBER, linewidth=2)
    ax.add_patch(api)
    ax.text(8, 8.7, '🔌 FLASK API', fontsize=13, fontweight='bold', color=AMBER, ha='center')
    ax.text(8, 8.3, 'Python REST Server', fontsize=9, color=TEXT_DIM, ha='center')

    api_items = ['JWT Auth', 'CORS', 'Crop API', 'Fertilizer API',
                 'Disease API', 'Weather API', 'Yield API', 'EDA API']
    for i, item in enumerate(api_items):
        row, col = divmod(i, 2)
        x = 6.8 + col * 2.0
        y = 7.6 - row * 0.55
        rect = FancyBboxPatch((x - 0.75, y - 0.18), 1.5, 0.36, boxstyle="round,pad=0.06",
                               facecolor='#1a2f20', edgecolor='#fbbf2450', linewidth=1)
        ax.add_patch(rect)
        ax.text(x, y, item, fontsize=7, color=TEXT, ha='center', va='center')

    # ML box
    ml = FancyBboxPatch((11, 5.5), 4.5, 3.5, boxstyle="round,pad=0.3",
                         facecolor='#0d2818', edgecolor=BLUE, linewidth=2)
    ax.add_patch(ml)
    ax.text(13.25, 8.7, '🤖 ML ENGINE', fontsize=13, fontweight='bold', color=BLUE, ha='center')
    ax.text(13.25, 8.3, 'scikit-learn Models', fontsize=9, color=TEXT_DIM, ha='center')

    models = [('Random Forest', 'Crop 98.4%', GREEN),
              ('Decision Tree', 'Fertilizer 99.5%', GREEN_MED),
              ('Random Forest', 'Disease 99.0%', GREEN),
              ('Rule Engine', 'Weather', AMBER),
              ('Factor Model', 'Yield', PURPLE)]
    for i, (name, acc, col) in enumerate(models):
        y = 7.7 - i * 0.55
        rect = FancyBboxPatch((11.4, y - 0.18), 3.7, 0.40, boxstyle="round,pad=0.06",
                               facecolor='#112030', edgecolor=f'{col}60', linewidth=1)
        ax.add_patch(rect)
        ax.text(12.0, y + 0.02, name, fontsize=7, color=TEXT, ha='left', va='center')
        ax.text(14.8, y + 0.02, acc, fontsize=7, color=col, ha='right', va='center', fontweight='bold')

    # Database box
    db = FancyBboxPatch((4, 1), 8, 3.5, boxstyle="round,pad=0.3",
                         facecolor='#0d2818', edgecolor=PURPLE, linewidth=2)
    ax.add_patch(db)
    ax.text(8, 4.1, '🗄️ MySQL DATABASE', fontsize=13, fontweight='bold', color=PURPLE, ha='center')
    ax.text(8, 3.7, 'XAMPP Compatible (Port 3306)', fontsize=9, color=TEXT_DIM, ha='center')

    tables = ['users', 'predictions', 'disease_detections',
              'fertilizer_predictions', 'crops', 'user_activity']
    for i, t in enumerate(tables):
        x = 5.0 + (i % 3) * 2.5
        y = 2.8 - (i // 3) * 0.7
        rect = FancyBboxPatch((x - 0.9, y - 0.22), 1.8, 0.44, boxstyle="round,pad=0.08",
                               facecolor='#1a1030', edgecolor='#c084fc50', linewidth=1)
        ax.add_patch(rect)
        ax.text(x, y, t, fontsize=7.5, color=TEXT, ha='center', va='center', family='monospace')

    # Arrows
    ax.annotate('', xy=(6, 7.25), xytext=(5, 7.25),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=2.5))
    ax.text(5.5, 7.55, 'HTTP/JSON', fontsize=7, color=TEXT_DIM, ha='center')

    ax.annotate('', xy=(11, 7.25), xytext=(10, 7.25),
                arrowprops=dict(arrowstyle='->', color=AMBER, lw=2.5))
    ax.text(10.5, 7.55, 'Model\nInference', fontsize=7, color=TEXT_DIM, ha='center')

    ax.annotate('', xy=(8, 4.5), xytext=(8, 5.5),
                arrowprops=dict(arrowstyle='->', color=PURPLE, lw=2.5))
    ax.text(8.5, 5.0, 'Read/Write', fontsize=7, color=TEXT_DIM, ha='center')

    save(fig, '01_system_architecture.png')


# ═══════════════════════════════════════════════════════════════
#  2. ML Pipeline Diagram
# ═══════════════════════════════════════════════════════════════
def draw_ml_pipeline():
    fig, ax = plt.subplots(1, 1, figsize=(16, 8), facecolor=BG)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 8)
    ax.set_facecolor(BG)
    ax.axis('off')

    ax.text(8, 7.5, '🤖 CropSense — ML Training & Prediction Pipeline', fontsize=18,
            fontweight='bold', color=GREEN_LIGHT, ha='center')

    # 3 rows for 3 models
    models = [
        ('🌾 Crop Recommendation', 'Random Forest', '98.41%',
         ['N, P, K', 'Temp, Humid', 'pH, Rainfall'],
         ['StandardScaler', '5-Model Compare', 'Best: RF'],
         ['Top 3 Crops', 'Confidence %', 'Save to DB'], GREEN),
        ('🧪 Fertilizer Advisor', 'Decision Tree', '99.50%',
         ['Temp, Humid', 'Moisture', 'Soil, Crop, NPK'],
         ['LabelEncoder', 'Decision Tree', 'max_depth=10'],
         ['Fertilizer', 'Confidence %', 'Usage Tips'], AMBER),
        ('🦠 Disease Detection', 'Random Forest', '99.00%',
         ['Image Upload', '→ Resize 64×64', '→ 27 Features'],
         ['RGB Stats (15)', 'Color Ratios (4)', 'Texture+HSV (8)'],
         ['Disease Name', 'Top 3 + Conf', 'Treatment'], BLUE),
    ]

    for row, (title, algo, acc, inputs, process, outputs, color) in enumerate(models):
        y_base = 5.8 - row * 2.2

        # Title
        ax.text(0.3, y_base + 0.6, title, fontsize=11, fontweight='bold', color=color)
        ax.text(4.5, y_base + 0.6, f'{algo} → {acc}', fontsize=9, color=TEXT_DIM,
                fontweight='bold')

        # Input box
        inp_box = FancyBboxPatch((0.3, y_base - 0.9), 3.5, 1.3, boxstyle="round,pad=0.15",
                                  facecolor='#0d2818', edgecolor=color, linewidth=1.5)
        ax.add_patch(inp_box)
        ax.text(2.05, y_base + 0.15, 'INPUT', fontsize=7, color=color, ha='center', fontweight='bold')
        for i, txt in enumerate(inputs):
            ax.text(2.05, y_base - 0.15 - i * 0.25, txt, fontsize=8, color=TEXT, ha='center')

        # Arrow
        ax.annotate('', xy=(5.2, y_base - 0.25), xytext=(3.8, y_base - 0.25),
                    arrowprops=dict(arrowstyle='->', color=color, lw=2))

        # Process box
        proc_box = FancyBboxPatch((5.2, y_base - 0.9), 4.5, 1.3, boxstyle="round,pad=0.15",
                                   facecolor='#0d2818', edgecolor=color, linewidth=1.5)
        ax.add_patch(proc_box)
        ax.text(7.45, y_base + 0.15, 'ML PROCESSING', fontsize=7, color=color, ha='center', fontweight='bold')
        for i, txt in enumerate(process):
            ax.text(7.45, y_base - 0.15 - i * 0.25, txt, fontsize=8, color=TEXT, ha='center')

        # Arrow
        ax.annotate('', xy=(11.1, y_base - 0.25), xytext=(9.7, y_base - 0.25),
                    arrowprops=dict(arrowstyle='->', color=color, lw=2))

        # Output box
        out_box = FancyBboxPatch((11.1, y_base - 0.9), 4.5, 1.3, boxstyle="round,pad=0.15",
                                  facecolor='#0d2818', edgecolor=color, linewidth=1.5)
        ax.add_patch(out_box)
        ax.text(13.35, y_base + 0.15, 'OUTPUT', fontsize=7, color=color, ha='center', fontweight='bold')
        for i, txt in enumerate(outputs):
            ax.text(13.35, y_base - 0.15 - i * 0.25, txt, fontsize=8, color=TEXT, ha='center')

    save(fig, '02_ml_pipeline.png')


# ═══════════════════════════════════════════════════════════════
#  3. Data Flow Diagram
# ═══════════════════════════════════════════════════════════════
def draw_data_flow():
    fig, ax = plt.subplots(1, 1, figsize=(14, 9), facecolor=BG)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)
    ax.set_facecolor(BG)
    ax.axis('off')

    ax.text(7, 8.5, '📊 CropSense — Data Flow Diagram', fontsize=18,
            fontweight='bold', color=GREEN_LIGHT, ha='center')

    # Actors
    actors = [
        (2, 7.5, '👤 User', TEXT),
        (7, 7.5, '🖥️ React Frontend', GREEN),
        (12, 7.5, '🔌 Flask API', AMBER),
    ]
    for x, y, label, col in actors:
        circle = plt.Circle((x, y), 0.6, facecolor='#0d2818', edgecolor=col, linewidth=2)
        ax.add_patch(circle)
        ax.text(x, y, label, fontsize=8, color=col, ha='center', va='center', fontweight='bold')

    # Steps
    steps = [
        (1, 6.2, '1. User inputs data\n   (sliders, forms, image)', TEXT_DIM),
        (1, 5.2, '2. Frontend validates\n   & sends POST request', GREEN),
        (1, 4.2, '3. Flask receives request\n   & extracts features', AMBER),
        (1, 3.2, '4. ML model processes\n   features → prediction', BLUE),
        (1, 2.2, '5. Results saved to\n   MySQL database', PURPLE),
        (1, 1.2, '6. JSON response sent\n   to frontend', AMBER),
        (1, 0.3, '7. React renders results\n   with animations', GREEN),
    ]

    for x, y, text, col in steps:
        rect = FancyBboxPatch((x - 0.5, y - 0.35), 5, 0.7, boxstyle="round,pad=0.1",
                               facecolor='#111f17', edgecolor=f'{col}80', linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + 2, y, text, fontsize=9, color=col, ha='center', va='center')

    # Right side - component boxes
    components = [
        (9, 6.2, '🤖 ML Models', 'RF, DT, Rule Engine', BLUE),
        (9, 5.0, '🗄️ MySQL', '6 tables, XAMPP', PURPLE),
        (9, 3.8, '📊 EDA Plots', '12 visualizations', GREEN),
        (9, 2.6, '🔐 JWT Auth', 'bcrypt + tokens', AMBER),
    ]

    for x, y, title, desc, col in components:
        rect = FancyBboxPatch((x - 0.3, y - 0.45), 4.5, 0.9, boxstyle="round,pad=0.12",
                               facecolor='#0d2818', edgecolor=col, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + 1.95, y + 0.15, title, fontsize=10, color=col, ha='center',
                va='center', fontweight='bold')
        ax.text(x + 1.95, y - 0.2, desc, fontsize=8, color=TEXT_DIM, ha='center', va='center')

    # Arrows between actors
    ax.annotate('', xy=(6.4, 7.5), xytext=(2.6, 7.5),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=2))
    ax.annotate('', xy=(11.4, 7.5), xytext=(7.6, 7.5),
                arrowprops=dict(arrowstyle='->', color=AMBER, lw=2))

    save(fig, '03_data_flow.png')


# ═══════════════════════════════════════════════════════════════
#  4. Feature Extraction Diagram (Disease)
# ═══════════════════════════════════════════════════════════════
def draw_feature_extraction():
    fig, ax = plt.subplots(1, 1, figsize=(14, 7), facecolor=BG)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7)
    ax.set_facecolor(BG)
    ax.axis('off')

    ax.text(7, 6.5, '🦠 Disease Detection — 27 Feature Extraction Pipeline', fontsize=16,
            fontweight='bold', color=GREEN_LIGHT, ha='center')

    # Input image
    img_box = FancyBboxPatch((0.3, 2.5), 2.5, 3.2, boxstyle="round,pad=0.15",
                              facecolor='#0d2818', edgecolor=GREEN, linewidth=2)
    ax.add_patch(img_box)
    ax.text(1.55, 5.4, '📸 Leaf Image', fontsize=11, color=GREEN, ha='center', fontweight='bold')
    ax.text(1.55, 5.0, 'JPG/PNG Upload', fontsize=8, color=TEXT_DIM, ha='center')
    ax.text(1.55, 4.4, '↓ Resize 64×64', fontsize=8, color=TEXT, ha='center')
    ax.text(1.55, 4.0, '↓ RGB Convert', fontsize=8, color=TEXT, ha='center')
    ax.text(1.55, 3.5, '↓ NumPy Array', fontsize=8, color=TEXT, ha='center')
    ax.text(1.55, 2.9, '(64 × 64 × 3)', fontsize=8, color=AMBER, ha='center', fontweight='bold')

    # Arrow
    ax.annotate('', xy=(4, 4.1), xytext=(2.8, 4.1),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=2.5))

    # Feature groups
    groups = [
        ('🔴🟢🔵 RGB Stats', '15 features', ['R: mean, std, median, min, max',
         'G: mean, std, median, min, max', 'B: mean, std, median, min, max'], '#ef4444'),
        ('🎨 Color Ratios', '4 features', ['Green ratio (G > R & G > B)',
         'Brown ratio (R > G, warm)', 'Yellow ratio (R,G > 150)', 'White ratio (R,G,B > 200)'], AMBER),
        ('📊 Entropy', '1 feature', ['Shannon entropy of', 'quantized color histogram', '(8 bins per channel)'], PURPLE),
        ('🧱 Texture', '3 features', ['Edge density (gradients)',
         'Contrast (8×8 patches)', 'Uniformity (variance)'], BLUE),
        ('🌈 HSV Stats', '4 features', ['Hue mean & std',
         'Saturation mean', 'Brightness mean', '(manual RGB→HSV)'], GREEN_MED),
    ]

    for i, (title, count, items, col) in enumerate(groups):
        y_base = 5.5 - i * 1.05
        rect = FancyBboxPatch((4, y_base - 0.35), 5, 0.75, boxstyle="round,pad=0.08",
                               facecolor='#111f17', edgecolor=f'{col}80', linewidth=1.5)
        ax.add_patch(rect)
        ax.text(4.3, y_base + 0.1, f'{title}', fontsize=9, color=col, fontweight='bold')
        ax.text(8.7, y_base + 0.1, count, fontsize=8, color=TEXT_DIM, ha='right', fontweight='bold')
        ax.text(4.3, y_base - 0.15, '  |  '.join(items[:2]), fontsize=6.5, color=TEXT_DIM)

    # Arrow to model
    ax.annotate('', xy=(10.3, 3.5), xytext=(9, 3.5),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=2.5))

    # ML Model box
    ml_box = FancyBboxPatch((10.3, 2), 3.3, 3.5, boxstyle="round,pad=0.15",
                             facecolor='#0d2818', edgecolor=BLUE, linewidth=2)
    ax.add_patch(ml_box)
    ax.text(11.95, 5.2, '🤖 Random Forest', fontsize=11, color=BLUE, ha='center', fontweight='bold')
    ax.text(11.95, 4.7, '150 trees', fontsize=9, color=TEXT_DIM, ha='center')
    ax.text(11.95, 4.1, '27 features →', fontsize=9, color=TEXT, ha='center')
    ax.text(11.95, 3.6, 'predict_proba()', fontsize=9, color=AMBER, ha='center', family='monospace')
    ax.text(11.95, 3.0, '↓ Output:', fontsize=9, color=TEXT, ha='center')
    ax.text(11.95, 2.6, 'Top 3 Diseases', fontsize=9, color=GREEN, ha='center', fontweight='bold')
    ax.text(11.95, 2.3, '+ Treatment Plan', fontsize=8, color=TEXT_DIM, ha='center')

    # Total features label
    ax.text(7, 0.8, '✅ Total: 27 features extracted from every image — no hardcoded values',
            fontsize=11, color=GREEN, ha='center', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#14532d', edgecolor=GREEN, linewidth=1.5))

    save(fig, '04_feature_extraction.png')


# ═══════════════════════════════════════════════════════════════
#  5. Tech Stack Diagram
# ═══════════════════════════════════════════════════════════════
def draw_tech_stack():
    fig, ax = plt.subplots(1, 1, figsize=(14, 7), facecolor=BG)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7)
    ax.set_facecolor(BG)
    ax.axis('off')

    ax.text(7, 6.5, '⚙️ CropSense — Technology Stack', fontsize=18,
            fontweight='bold', color=GREEN_LIGHT, ha='center')

    layers = [
        ('FRONTEND', 5.0, [
            ('React 18', 'UI Framework', GREEN),
            ('Vite', 'Build Tool', GREEN_MED),
            ('React Router', 'Navigation', GREEN),
            ('Vanilla CSS', 'Glassmorphism', GREEN_MED),
        ]),
        ('BACKEND', 3.5, [
            ('Flask', 'REST API', AMBER),
            ('Flask-JWT', 'Auth', AMBER),
            ('Flask-CORS', 'Cross-Origin', AMBER),
            ('Pillow', 'Image Proc', AMBER),
        ]),
        ('ML / DATA SCIENCE', 2.0, [
            ('scikit-learn', 'ML Models', BLUE),
            ('NumPy', 'Computation', BLUE),
            ('Pandas', 'Data', BLUE),
            ('Matplotlib', 'EDA Plots', BLUE),
        ]),
        ('DATABASE', 0.5, [
            ('MySQL', 'Database', PURPLE),
            ('XAMPP', 'Server', PURPLE),
            ('mysql-connector', 'Driver', PURPLE),
            ('bcrypt', 'Passwords', PURPLE),
        ]),
    ]

    for layer_name, y, items in layers:
        # Layer background
        bg = FancyBboxPatch((0.5, y - 0.45), 13, 1.2, boxstyle="round,pad=0.1",
                             facecolor='#0d1a12', edgecolor='#ffffff15', linewidth=1)
        ax.add_patch(bg)
        ax.text(1.2, y + 0.35, layer_name, fontsize=8, color=TEXT_DIM, fontweight='bold')

        for i, (name, desc, col) in enumerate(items):
            x = 2.0 + i * 3.2
            rect = FancyBboxPatch((x - 0.8, y - 0.3), 2.5, 0.85, boxstyle="round,pad=0.1",
                                   facecolor='#14261d', edgecolor=col, linewidth=1.5)
            ax.add_patch(rect)
            ax.text(x + 0.45, y + 0.2, name, fontsize=10, color=col, ha='center',
                    va='center', fontweight='bold')
            ax.text(x + 0.45, y - 0.1, desc, fontsize=7.5, color=TEXT_DIM, ha='center', va='center')

    save(fig, '05_tech_stack.png')


# ═══════════════════════════════════════════════════════════════
#  6. Database ER Diagram
# ═══════════════════════════════════════════════════════════════
def draw_er_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(16, 9), facecolor=BG)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.set_facecolor(BG)
    ax.axis('off')

    ax.text(8, 8.5, '🗄️ CropSense — Database Schema (ER Diagram)', fontsize=18,
            fontweight='bold', color=GREEN_LIGHT, ha='center')

    tables = [
        ('users', 2, 6, ['id (PK)', 'name', 'email (UK)', 'password_hash', 'created_at'], PURPLE),
        ('predictions', 7, 7, ['id (PK)', 'user_id (FK)', 'N, P, K, temp...', 'predicted_crop', 'confidence'], GREEN),
        ('disease_detections', 12, 7, ['id (PK)', 'image_filename', 'detected_disease', 'confidence', 'treatment'], RED),
        ('fertilizer_predictions', 7, 3, ['id (PK)', 'soil_type, crop_type', 'N, P, K', 'predicted_fertilizer', 'confidence'], AMBER),
        ('crops', 12, 3, ['id (PK)', 'name (UK)', 'description', 'season, soil', 'nutrients, diseases'], BLUE),
        ('user_activity', 2, 2, ['id (PK)', 'user_id (FK)', 'activity_type', 'details', 'created_at'], GREEN_MED),
    ]

    for name, x, y, fields, col in tables:
        # Table header
        header = FancyBboxPatch((x - 1.8, y + 0.2), 3.6, 0.5, boxstyle="round,pad=0.08",
                                 facecolor=col, edgecolor=col, linewidth=1)
        ax.add_patch(header)
        ax.text(x, y + 0.45, name, fontsize=10, color='#000000', ha='center',
                va='center', fontweight='bold', family='monospace')

        # Fields
        body = FancyBboxPatch((x - 1.8, y - len(fields) * 0.32 - 0.05), 3.6,
                               len(fields) * 0.32 + 0.25, boxstyle="round,pad=0.08",
                               facecolor='#111f17', edgecolor=f'{col}60', linewidth=1)
        ax.add_patch(body)
        for i, f in enumerate(fields):
            ax.text(x, y - 0.1 - i * 0.32, f, fontsize=7.5, color=TEXT_DIM,
                    ha='center', va='center', family='monospace')

    # Relationship arrows
    ax.annotate('', xy=(5.2, 7), xytext=(3.8, 6.5),
                arrowprops=dict(arrowstyle='->', color='#ffffff40', lw=1.5))
    ax.annotate('', xy=(5.2, 3.5), xytext=(3.8, 2.5),
                arrowprops=dict(arrowstyle='->', color='#ffffff40', lw=1.5))

    save(fig, '06_er_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  7. Algorithm Accuracy Comparison
# ═══════════════════════════════════════════════════════════════
def draw_accuracy_chart():
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), facecolor=BG)

    for ax in axes:
        ax.set_facecolor(BG)

    fig.suptitle('📊 CropSense — ML Model Accuracy Comparison', fontsize=16,
                 fontweight='bold', color=GREEN_LIGHT, y=0.98)

    # Crop model comparison
    models = ['Random\nForest', 'SVM', 'KNN', 'Decision\nTree', 'Logistic\nRegression']
    accs = [98.41, 97.27, 96.59, 97.05, 95.23]
    colors = [GREEN if a == max(accs) else '#4ade8080' for a in accs]
    bars = axes[0].bar(models, accs, color=colors, edgecolor='white', linewidth=0.5)
    axes[0].set_ylim(93, 100)
    axes[0].set_title('🌾 Crop Recommendation', fontsize=11, color=GREEN, fontweight='bold')
    axes[0].set_ylabel('Accuracy %', fontsize=9, color=TEXT_DIM)
    axes[0].tick_params(colors=TEXT_DIM, labelsize=7)
    for bar, acc in zip(bars, accs):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                     f'{acc}%', ha='center', fontsize=8, color=TEXT, fontweight='bold')
    axes[0].spines['top'].set_visible(False)
    axes[0].spines['right'].set_visible(False)
    axes[0].spines['bottom'].set_color(TEXT_DIM)
    axes[0].spines['left'].set_color(TEXT_DIM)

    # Fertilizer
    fert_metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
    fert_vals = [99.50, 99.50, 99.50, 99.50]
    bars2 = axes[1].bar(fert_metrics, fert_vals, color=AMBER, edgecolor='white', linewidth=0.5)
    axes[1].set_ylim(97, 100.5)
    axes[1].set_title('🧪 Fertilizer Advisor', fontsize=11, color=AMBER, fontweight='bold')
    axes[1].tick_params(colors=TEXT_DIM, labelsize=8)
    for bar, v in zip(bars2, fert_vals):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                     f'{v}%', ha='center', fontsize=9, color=TEXT, fontweight='bold')
    axes[1].spines['top'].set_visible(False)
    axes[1].spines['right'].set_visible(False)
    axes[1].spines['bottom'].set_color(TEXT_DIM)
    axes[1].spines['left'].set_color(TEXT_DIM)

    # Disease
    diseases = ['Healthy', 'Bact.\nBlight', 'Leaf\nSpot', 'Rust', 'Powdery\nMildew']
    d_accs = [100, 95, 100, 100, 100]
    bars3 = axes[2].bar(diseases, d_accs, color=BLUE, edgecolor='white', linewidth=0.5)
    axes[2].set_ylim(92, 102)
    axes[2].set_title('🦠 Disease Detection', fontsize=11, color=BLUE, fontweight='bold')
    axes[2].tick_params(colors=TEXT_DIM, labelsize=7)
    for bar, v in zip(bars3, d_accs):
        axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                     f'{v}%', ha='center', fontsize=8, color=TEXT, fontweight='bold')
    axes[2].spines['top'].set_visible(False)
    axes[2].spines['right'].set_visible(False)
    axes[2].spines['bottom'].set_color(TEXT_DIM)
    axes[2].spines['left'].set_color(TEXT_DIM)

    plt.tight_layout()
    save(fig, '07_accuracy_comparison.png')


# ═══════════════════════════════════════════════════════════════
#  Run all
# ═══════════════════════════════════════════════════════════════
print("=" * 50)
print("  📊 Generating CropSense Diagrams")
print("=" * 50)

draw_system_architecture()
draw_ml_pipeline()
draw_data_flow()
draw_feature_extraction()
draw_tech_stack()
draw_er_diagram()
draw_accuracy_chart()

print("\n✅ All 7 diagrams saved to docs/diagrams/")
print("=" * 50)

"""
CropSense — Simple Academic Diagrams (white background, basic shapes)
Generates: DFD, Architecture, Use Case, Sequence, Activity, Class Diagram
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
import os

SAVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams')
os.makedirs(SAVE_DIR, exist_ok=True)

# Simple colors
BLACK = '#000000'
WHITE = '#ffffff'
LIGHT_GRAY = '#f0f0f0'
GRAY = '#cccccc'
DARK_GRAY = '#555555'
BLUE = '#4a90d9'
LIGHT_BLUE = '#d6e8f7'
GREEN = '#5cb85c'
LIGHT_GREEN = '#d4edda'
ORANGE = '#f0ad4e'
LIGHT_ORANGE = '#ffeeba'
RED = '#d9534f'
LIGHT_RED = '#f8d7da'
PURPLE = '#9b59b6'
LIGHT_PURPLE = '#e8daef'


def save(fig, name):
    fig.savefig(os.path.join(SAVE_DIR, name), dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close(fig)
    print(f"  [OK] {name}")


def draw_box(ax, x, y, w, h, text, fill=LIGHT_BLUE, edge=BLUE, fontsize=9, bold=False):
    rect = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.05",
                           facecolor=fill, edgecolor=edge, linewidth=1.5)
    ax.add_patch(rect)
    weight = 'bold' if bold else 'normal'
    ax.text(x, y, text, fontsize=fontsize, ha='center', va='center',
            fontweight=weight, color=BLACK)


def draw_circle(ax, x, y, r, text, fill=LIGHT_GREEN, edge=GREEN, fontsize=8):
    circle = plt.Circle((x, y), r, facecolor=fill, edgecolor=edge, linewidth=1.5)
    ax.add_patch(circle)
    ax.text(x, y, text, fontsize=fontsize, ha='center', va='center', color=BLACK)


def draw_ellipse(ax, x, y, w, h, text, fill=LIGHT_BLUE, edge=BLUE, fontsize=8):
    ellipse = mpatches.Ellipse((x, y), w, h, facecolor=fill, edgecolor=edge, linewidth=1.5)
    ax.add_patch(ellipse)
    ax.text(x, y, text, fontsize=fontsize, ha='center', va='center', color=BLACK)


def arrow(ax, x1, y1, x2, y2, label='', color=BLACK, style='->', lw=1.2):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw))
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx, my + 0.15, label, fontsize=7, ha='center', va='bottom',
                color=DARK_GRAY, style='italic')


# ═══════════════════════════════════════════════════════════════
#  1. DATA FLOW DIAGRAM (DFD - Level 0 and Level 1)
# ═══════════════════════════════════════════════════════════════
def draw_dfd():
    fig, axes = plt.subplots(1, 2, figsize=(16, 8), facecolor=WHITE)

    # --- Level 0 (Context Diagram) ---
    ax = axes[0]
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 8)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('DFD Level 0 (Context Diagram)', fontsize=12, fontweight='bold', pad=10)

    # External entities (rectangles)
    draw_box(ax, 4, 7, 2.5, 0.7, 'Farmer / User', LIGHT_GREEN, GREEN, 10, True)
    draw_box(ax, 1.5, 1, 2.5, 0.7, 'MySQL Database', LIGHT_ORANGE, ORANGE, 10, True)
    draw_box(ax, 6.5, 1, 2.5, 0.7, 'ML Models (.pkl)', LIGHT_PURPLE, PURPLE, 10, True)

    # Central process (circle)
    draw_circle(ax, 4, 4, 1.3, 'CropSense\nSystem', LIGHT_BLUE, BLUE, 10)

    # Arrows
    arrow(ax, 4, 6.6, 4, 5.3, 'Soil data, Images,\nWeather params')
    arrow(ax, 4, 2.7, 4, 3.3, '', DARK_GRAY, '<-')
    ax.text(4, 3.0, 'Predictions,\nAdvisories', fontsize=7, ha='center', color=DARK_GRAY, style='italic')

    arrow(ax, 2.7, 4, 1.5, 1.7, 'Store/Retrieve\nrecords')
    arrow(ax, 5.3, 4, 6.5, 1.7, 'Load models,\nPredict')

    # --- Level 1 (Detailed DFD) ---
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('DFD Level 1 (Detailed)', fontsize=12, fontweight='bold', pad=10)

    # External entity
    draw_box(ax, 5, 9.2, 2, 0.6, 'Farmer / User', LIGHT_GREEN, GREEN, 9, True)

    # Processes (circles)
    processes = [
        (2, 7, '1.0\nUser Auth'),
        (5, 7, '2.0\nCrop\nPredict'),
        (8, 7, '3.0\nFertilizer\nAdvisor'),
        (2, 4.5, '4.0\nDisease\nDetect'),
        (5, 4.5, '5.0\nWeather\nAdvisory'),
        (8, 4.5, '6.0\nYield\nEstimate'),
    ]
    for x, y, text in processes:
        draw_circle(ax, x, y, 0.85, text, LIGHT_BLUE, BLUE, 7)

    # Data stores (open rectangles)
    stores = [
        (2, 2, 'D1: users'),
        (5, 2, 'D2: predictions'),
        (8, 2, 'D3: disease_detections'),
    ]
    for x, y, text in stores:
        ax.plot([x-1.2, x+1.2], [y+0.25, y+0.25], color=BLACK, lw=1.5)
        ax.plot([x-1.2, x+1.2], [y-0.25, y-0.25], color=BLACK, lw=1.5)
        ax.plot([x-1.2, x-1.2], [y-0.25, y+0.25], color=BLACK, lw=1.5)
        ax.text(x, y, text, fontsize=7, ha='center', va='center', color=BLACK)

    # Arrows from user
    arrow(ax, 4, 9.0, 2, 7.85, 'Credentials')
    arrow(ax, 5, 8.9, 5, 7.85, 'Soil/Weather')
    arrow(ax, 6, 9.0, 8, 7.85, 'Soil/Crop')
    arrow(ax, 3.5, 8.9, 2, 5.35, 'Leaf Image')
    arrow(ax, 5, 8.9, 5, 5.35, 'Weather')
    arrow(ax, 6.5, 8.9, 8, 5.35, 'Farm data')

    # Arrows to data stores
    arrow(ax, 2, 6.15, 2, 2.25, '')
    arrow(ax, 5, 6.15, 5, 2.25, '')
    arrow(ax, 8, 3.65, 8, 2.25, '')

    plt.tight_layout()
    save(fig, '08_dfd_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  2. ARCHITECTURE DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_architecture():
    fig, ax = plt.subplots(1, 1, figsize=(12, 8), facecolor=WHITE)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('System Architecture Diagram', fontsize=14, fontweight='bold', pad=10)

    # Presentation Layer
    rect = FancyBboxPatch((0.5, 6), 11, 1.5, boxstyle="round,pad=0.1",
                           facecolor=LIGHT_BLUE, edgecolor=BLUE, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(6, 7.2, 'PRESENTATION LAYER (Frontend)', fontsize=11, fontweight='bold',
            ha='center', color=BLACK)
    pages = ['Landing', 'Login', 'Dashboard', 'Crop\nPredict', 'Fertilizer',
             'Disease', 'Weather', 'Yield', 'Insights', 'Crops']
    for i, p in enumerate(pages):
        x = 1.2 + i * 1.05
        draw_box(ax, x, 6.4, 0.9, 0.5, p, WHITE, BLUE, 6)

    # Arrow
    arrow(ax, 6, 6, 6, 5.5, 'HTTP / REST API', DARK_GRAY)

    # Application Layer
    rect = FancyBboxPatch((0.5, 3.5), 11, 2, boxstyle="round,pad=0.1",
                           facecolor=LIGHT_GREEN, edgecolor=GREEN, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(6, 5.2, 'APPLICATION LAYER (Flask Backend)', fontsize=11, fontweight='bold',
            ha='center', color=BLACK)

    # Sub-components
    draw_box(ax, 2, 4.3, 2.2, 0.6, 'JWT Auth\nMiddleware', WHITE, GREEN, 8)
    draw_box(ax, 4.8, 4.3, 2.2, 0.6, 'API Route\nHandlers', WHITE, GREEN, 8)
    draw_box(ax, 7.6, 4.3, 2.2, 0.6, 'Feature\nExtraction', WHITE, GREEN, 8)
    draw_box(ax, 10, 4.3, 1.5, 0.6, 'CORS', WHITE, GREEN, 8)

    # Arrow
    arrow(ax, 6, 3.5, 6, 3, '', DARK_GRAY)

    # ML Layer
    rect = FancyBboxPatch((0.5, 1.5), 5.5, 1.2, boxstyle="round,pad=0.1",
                           facecolor=LIGHT_PURPLE, edgecolor=PURPLE, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(3.25, 2.45, 'ML ENGINE (scikit-learn)', fontsize=10, fontweight='bold',
            ha='center', color=BLACK)
    models = ['Random Forest\n(Crop)', 'Decision Tree\n(Fertilizer)', 'Random Forest\n(Disease)']
    for i, m in enumerate(models):
        draw_box(ax, 1.5 + i * 1.8, 1.85, 1.6, 0.5, m, WHITE, PURPLE, 7)

    # Database Layer
    rect = FancyBboxPatch((6.5, 1.5), 5, 1.2, boxstyle="round,pad=0.1",
                           facecolor=LIGHT_ORANGE, edgecolor=ORANGE, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(9, 2.45, 'DATABASE (MySQL / XAMPP)', fontsize=10, fontweight='bold',
            ha='center', color=BLACK)
    tables = ['users', 'predictions', 'disease\ndetections', 'crops']
    for i, t in enumerate(tables):
        draw_box(ax, 7.2 + i * 1.3, 1.85, 1.1, 0.5, t, WHITE, ORANGE, 7)

    # Labels
    ax.text(0.2, 7.0, 'React\n+ Vite', fontsize=7, color=DARK_GRAY, ha='center')
    ax.text(0.2, 4.3, 'Python\nFlask', fontsize=7, color=DARK_GRAY, ha='center')

    save(fig, '09_architecture_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  3. USE CASE DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_use_case():
    fig, ax = plt.subplots(1, 1, figsize=(12, 10), facecolor=WHITE)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('Use Case Diagram', fontsize=14, fontweight='bold', pad=10)

    # System boundary
    rect = FancyBboxPatch((3, 0.5), 6.5, 9, boxstyle="round,pad=0.15",
                           facecolor=WHITE, edgecolor=BLACK, linewidth=2, linestyle='--')
    ax.add_patch(rect)
    ax.text(6.25, 9.2, 'CropSense System', fontsize=12, fontweight='bold',
            ha='center', color=BLACK)

    # Actor - Farmer (stick figure)
    def draw_actor(ax, x, y, label):
        ax.plot(x, y + 0.4, 'o', color=BLACK, markersize=8)  # head
        ax.plot([x, x], [y + 0.3, y - 0.1], color=BLACK, lw=1.5)  # body
        ax.plot([x - 0.3, x, x + 0.3], [y + 0.15, y + 0.05, y + 0.15], color=BLACK, lw=1.5)  # arms
        ax.plot([x - 0.2, x, x + 0.2], [y - 0.4, y - 0.1, y - 0.4], color=BLACK, lw=1.5)  # legs
        ax.text(x, y - 0.6, label, fontsize=9, ha='center', fontweight='bold')

    draw_actor(ax, 1.2, 7, 'Farmer')
    draw_actor(ax, 1.2, 3, 'Admin')
    draw_actor(ax, 11, 5, 'ML\nEngine')

    # Use cases (ellipses)
    use_cases = [
        (6.25, 8.5, 'Register / Login'),
        (6.25, 7.5, 'Get Crop Recommendation'),
        (6.25, 6.5, 'Get Fertilizer Advice'),
        (6.25, 5.5, 'Upload Leaf Image'),
        (6.25, 4.5, 'Detect Disease (Manual)'),
        (6.25, 3.5, 'Get Weather Advisory'),
        (6.25, 2.5, 'Estimate Yield'),
        (6.25, 1.5, 'View Crop Encyclopedia'),
    ]
    for x, y, text in use_cases:
        draw_ellipse(ax, x, y, 3.5, 0.7, text, LIGHT_BLUE, BLUE, 8)

    # Lines from Farmer to use cases
    for x, y, text in use_cases:
        ax.plot([1.7, x - 1.75], [7 if y > 5 else 3, y], color=BLACK, lw=0.8)

    # Lines from ML Engine
    ml_cases = [6.25, 6.25, 6.25, 6.25]
    ml_ys = [7.5, 6.5, 5.5, 4.5]
    for y in ml_ys:
        ax.plot([10.5, 8], [5, y], color=DARK_GRAY, lw=0.8, linestyle='--')

    # Include/Extend labels
    ax.text(9, 6.5, '<<uses>>', fontsize=7, color=DARK_GRAY, ha='center',
            style='italic', rotation=-20)

    save(fig, '10_use_case_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  4. SEQUENCE DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_sequence():
    fig, ax = plt.subplots(1, 1, figsize=(14, 10), facecolor=WHITE)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('Sequence Diagram — Crop Prediction Flow', fontsize=14,
                 fontweight='bold', pad=10)

    # Lifelines
    lifelines = [
        (2, 'User\n(Browser)'),
        (5, 'React\nFrontend'),
        (8, 'Flask\nAPI'),
        (10.5, 'ML\nModel'),
        (12.5, 'MySQL\nDatabase'),
    ]

    for x, label in lifelines:
        draw_box(ax, x, 9.3, 1.8, 0.8, label, LIGHT_BLUE, BLUE, 8, True)
        ax.plot([x, x], [8.9, 0.8], color=GRAY, lw=1, linestyle='--')
        draw_box(ax, x, 0.5, 1.8, 0.5, label.split('\n')[0], LIGHT_BLUE, BLUE, 7)

    # Messages
    messages = [
        (2, 5, 8.2, '1. Enter soil data (N, P, K, temp, pH, humidity, rainfall)', BLACK),
        (5, 8, 7.4, '2. POST /api/predict/crop  {JSON body}', BLUE),
        (8, 10.5, 6.6, '3. scaler.transform(features)', PURPLE),
        (10.5, 8, 5.8, '4. model.predict_proba(features)', PURPLE),
        (8, 12.5, 5.0, '5. INSERT INTO predictions', ORANGE),
        (12.5, 8, 4.2, '6. OK (saved)', ORANGE),
        (8, 5, 3.4, '7. JSON {top_3_crops, confidence}', GREEN),
        (5, 2, 2.6, '8. Display results with confidence bars', BLACK),
    ]

    for x1, x2, y, text, color in messages:
        # Arrow
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5))
        # Label
        label_x = (x1 + x2) / 2
        ax.text(label_x, y + 0.15, text, fontsize=7, ha='center', va='bottom',
                color=color)

    # Activation bars (thin rectangles on lifelines)
    for x, y_start, y_end in [(5, 8.3, 2.5), (8, 7.5, 3.3), (10.5, 6.7, 5.7), (12.5, 5.1, 4.1)]:
        rect = FancyBboxPatch((x - 0.12, y_end), 0.24, y_start - y_end,
                               boxstyle="square,pad=0", facecolor=LIGHT_BLUE, edgecolor=BLUE, linewidth=1)
        ax.add_patch(rect)

    save(fig, '11_sequence_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  5. ACTIVITY DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_activity():
    fig, ax = plt.subplots(1, 1, figsize=(10, 14), facecolor=WHITE)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('Activity Diagram — Disease Detection Flow', fontsize=14,
                 fontweight='bold', pad=10)

    # Start node
    ax.plot(5, 13.5, 'o', color=BLACK, markersize=12, markerfacecolor=BLACK)

    activities = [
        (5, 12.5, 'User opens Disease Detection page'),
        (5, 11.2, 'Choose input method'),
    ]

    for x, y, text in activities:
        draw_box(ax, x, y, 4, 0.6, text, LIGHT_BLUE, BLUE, 9)

    arrow(ax, 5, 13.3, 5, 12.8)
    arrow(ax, 5, 12.2, 5, 11.5)

    # Decision diamond
    diamond_y = 10.2
    diamond = plt.Polygon([[5, diamond_y + 0.5], [6.2, diamond_y],
                            [5, diamond_y - 0.5], [3.8, diamond_y]],
                           facecolor=LIGHT_ORANGE, edgecolor=ORANGE, linewidth=1.5)
    ax.add_patch(diamond)
    ax.text(5, diamond_y, 'Input\nMethod?', fontsize=8, ha='center', va='center')

    arrow(ax, 5, 10.7, 5, 10.5)

    # Left branch - Image
    ax.text(3.2, 10.2, 'Image', fontsize=8, color=DARK_GRAY, fontweight='bold')
    arrow(ax, 3.8, 10.2, 2.5, 9.5)

    left_steps = [
        (2.5, 9.2, 'Upload leaf image'),
        (2.5, 8.0, 'Resize to 64x64 RGB'),
        (2.5, 6.8, 'Extract 27 features\n(RGB + Color + Texture + HSV)'),
    ]
    for x, y, text in left_steps:
        draw_box(ax, x, y, 3.5, 0.7, text, LIGHT_GREEN, GREEN, 8)
    arrow(ax, 2.5, 8.85, 2.5, 8.35)
    arrow(ax, 2.5, 7.65, 2.5, 7.15)

    # Right branch - Manual
    ax.text(6.8, 10.2, 'Manual', fontsize=8, color=DARK_GRAY, fontweight='bold')
    arrow(ax, 6.2, 10.2, 7.5, 9.5)

    right_steps = [
        (7.5, 9.2, 'Fill symptom form\n(7 fields)'),
        (7.5, 8.0, 'Submit to API'),
        (7.5, 6.8, 'Rule-based scoring\n(5 disease profiles)'),
    ]
    for x, y, text in right_steps:
        draw_box(ax, x, y, 3.5, 0.7, text, LIGHT_PURPLE, PURPLE, 8)
    arrow(ax, 7.5, 8.85, 7.5, 8.35)
    arrow(ax, 7.5, 7.65, 7.5, 7.15)

    # Merge
    arrow(ax, 2.5, 6.45, 5, 5.8)
    arrow(ax, 7.5, 6.45, 5, 5.8)

    # Common path
    common_steps = [
        (5, 5.5, 'ML Model predicts disease'),
        (5, 4.3, 'Calculate confidence %\nfor top 3 diseases'),
        (5, 3.1, 'Save result to MySQL'),
        (5, 1.9, 'Display results:\nDisease + Treatment + Severity'),
    ]
    for x, y, text in common_steps:
        draw_box(ax, x, y, 4.5, 0.7, text, LIGHT_BLUE, BLUE, 8)
    arrow(ax, 5, 5.15, 5, 4.65)
    arrow(ax, 5, 3.95, 5, 3.45)
    arrow(ax, 5, 2.75, 5, 2.25)

    # End node
    arrow(ax, 5, 1.55, 5, 1.0)
    ax.plot(5, 0.7, 'o', color=BLACK, markersize=14, markerfacecolor=WHITE, markeredgewidth=2.5)
    ax.plot(5, 0.7, 'o', color=BLACK, markersize=8, markerfacecolor=BLACK)

    save(fig, '12_activity_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  6. CLASS DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_class_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(14, 10), facecolor=WHITE)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.set_facecolor(WHITE)
    ax.axis('off')
    ax.set_title('Class Diagram (Backend Components)', fontsize=14,
                 fontweight='bold', pad=10)

    def draw_class(ax, x, y, name, attrs, methods, w=3, color=BLUE):
        total_lines = 1 + len(attrs) + len(methods)
        h = 0.35 * total_lines + 0.3
        light = LIGHT_BLUE if color == BLUE else LIGHT_GREEN if color == GREEN else LIGHT_ORANGE if color == ORANGE else LIGHT_PURPLE

        # Class name header
        header = FancyBboxPatch((x - w/2, y + h/2 - 0.4), w, 0.45,
                                 boxstyle="square,pad=0.02", facecolor=light, edgecolor=color, lw=1.5)
        ax.add_patch(header)
        ax.text(x, y + h/2 - 0.18, name, fontsize=9, ha='center', va='center',
                fontweight='bold', color=BLACK)

        # Attributes section
        attr_h = len(attrs) * 0.3 + 0.1
        attr_box = FancyBboxPatch((x - w/2, y + h/2 - 0.4 - attr_h), w, attr_h,
                                    boxstyle="square,pad=0.02", facecolor=WHITE, edgecolor=color, lw=1)
        ax.add_patch(attr_box)
        for i, a in enumerate(attrs):
            ax.text(x - w/2 + 0.15, y + h/2 - 0.55 - i * 0.3, a,
                    fontsize=7, color=DARK_GRAY, family='monospace')

        # Methods section
        meth_h = len(methods) * 0.3 + 0.1
        meth_box = FancyBboxPatch((x - w/2, y + h/2 - 0.4 - attr_h - meth_h), w, meth_h,
                                    boxstyle="square,pad=0.02", facecolor=WHITE, edgecolor=color, lw=1)
        ax.add_patch(meth_box)
        for i, m in enumerate(methods):
            ax.text(x - w/2 + 0.15, y + h/2 - 0.45 - attr_h - i * 0.3, m,
                    fontsize=7, color=BLACK, family='monospace')

        return y + h/2 - 0.4 - attr_h - meth_h  # bottom y

    # FlaskApp class
    draw_class(ax, 3, 8, 'FlaskApp',
               ['- app: Flask', '- jwt: JWTManager', '- cors: CORS'],
               ['+ init_db()', '+ get_db()', '+ run()'],
               3.2, BLUE)

    # CropModel
    draw_class(ax, 7.5, 8.5, 'CropModel',
               ['- model: RandomForest', '- scaler: StandardScaler', '- encoder: LabelEncoder'],
               ['+ predict(features)', '+ predict_proba()', '+ get_top_3()'],
               3.5, GREEN)

    # DiseaseModel
    draw_class(ax, 12, 8.5, 'DiseaseModel',
               ['- model: RandomForest', '- encoder: LabelEncoder', '- n_features: 27'],
               ['+ extract_features(img)', '+ predict(features)', '+ get_top_3()'],
               3.5, PURPLE)

    # FertilizerModel
    draw_class(ax, 3, 4, 'FertilizerModel',
               ['- model: DecisionTree', '- soil_encoder', '- crop_encoder'],
               ['+ predict(features)', '+ get_tips()'],
               3.2, ORANGE)

    # User
    draw_class(ax, 7.5, 4.5, 'User',
               ['- id: int', '- name: str', '- email: str', '- password_hash: str'],
               ['+ register()', '+ login()', '+ get_profile()'],
               3, BLUE)

    # Database
    draw_class(ax, 12, 4, 'Database',
               ['- host: str', '- port: int', '- user: str', '- db_name: str'],
               ['+ connect()', '+ execute(sql)', '+ save_prediction()'],
               3.2, ORANGE)

    # Relationships
    arrow(ax, 4.6, 7.5, 5.8, 8, '', DARK_GRAY)
    arrow(ax, 4.6, 7.3, 5.8, 7.8, '', DARK_GRAY)
    ax.text(5.2, 8.1, 'uses', fontsize=7, color=DARK_GRAY, style='italic')

    arrow(ax, 9.2, 8, 10.3, 8, '', DARK_GRAY)
    ax.text(9.7, 8.2, 'uses', fontsize=7, color=DARK_GRAY, style='italic')

    arrow(ax, 3, 5.5, 3, 6.2, '', DARK_GRAY)
    ax.text(3.3, 5.9, 'uses', fontsize=7, color=DARK_GRAY, style='italic')

    arrow(ax, 9, 4.5, 10.4, 4.2, '', DARK_GRAY)
    ax.text(9.7, 4.5, 'stores in', fontsize=7, color=DARK_GRAY, style='italic')

    save(fig, '13_class_diagram.png')


# ═══════════════════════════════════════════════════════════════
#  Run all
# ═══════════════════════════════════════════════════════════════
print("=" * 50)
print("  Generating Simple Academic Diagrams")
print("=" * 50)

draw_dfd()
draw_architecture()
draw_use_case()
draw_sequence()
draw_activity()
draw_class_diagram()

print("\n  All 6 diagrams saved to docs/diagrams/")
print("=" * 50)

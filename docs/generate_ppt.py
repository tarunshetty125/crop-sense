"""
CropSense — Generate PPT matching the reference Healthcare AI PPT structure.
12 slides, same layout names, same formatting approach.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

# Load reference PPT as template for slide layouts
ref_prs = Presentation('/Users/tarunshetty/Desktop/AgriSense/Healthcare_AI_Heart_Disease_Prediction_PPT.pptx')
# Get layouts from reference
title_layout = ref_prs.slide_layouts[0]  # Title Slide
content_layout = ref_prs.slide_layouts[1]  # Title and Content

# Create new presentation using reference as base (keeps theme)
prs = Presentation('/Users/tarunshetty/Desktop/AgriSense/Healthcare_AI_Heart_Disease_Prediction_PPT.pptx')

# Remove all existing slides
while len(prs.slides) > 0:
    rId = prs.slides._sldIdLst[0].rId
    prs.part.drop_rel(rId)
    prs.slides._sldIdLst.remove(prs.slides._sldIdLst[0])

# Helper function
def add_title_content_slide(prs, title, bullets, sub_bullets=None):
    """Add a slide with title and bullet content."""
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and Content

    # Set title
    title_shape = slide.placeholders[0]
    title_shape.text = title

    # Set body
    body = slide.placeholders[1]
    tf = body.text_frame
    tf.clear()

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        if isinstance(bullet, tuple):
            # (text, bold, font_size)
            text, bold, size = bullet
            p.text = text
            if p.runs:
                p.runs[0].font.bold = bold
                if size:
                    p.runs[0].font.size = Pt(size)
            else:
                run = p.add_run()
                run.text = text
                run.font.bold = bold
                if size:
                    run.font.size = Pt(size)
        else:
            p.text = bullet

    return slide


# ═══════════════════════════════════════════════════════════════
#  SLIDE 1: Title Slide
# ═══════════════════════════════════════════════════════════════
slide1 = prs.slides.add_slide(prs.slide_layouts[0])  # Title Slide
title = slide1.placeholders[0]
title.text = "CropSense: Integrated Agricultural Decision Support System for Crop and Disease Prediction"
subtitle = slide1.placeholders[1]
subtitle.text = "Sowmya V."


# ═══════════════════════════════════════════════════════════════
#  SLIDE 2: Problem Statement
# ═══════════════════════════════════════════════════════════════
add_title_content_slide(prs, "Problem Statement", [
    "Agriculture is the backbone of the Indian economy, yet farmers face critical challenges that lead to significant crop losses and reduced income.",
    "Traditional farming relies on experience rather than data-driven decisions, leading to suboptimal crop selection, delayed disease detection, and improper fertilizer usage.",
    "India loses approximately ₹50,000 crore annually to crop diseases alone. Up to 30% of yield loss is attributed to wrong crop selection.",
    "The goal is to build an ML-powered decision support system that predicts optimal crops, detects plant diseases, recommends fertilizers, and estimates yield using scientific data analysis.",
])


# ═══════════════════════════════════════════════════════════════
#  SLIDE 3: Project Objectives
# ═══════════════════════════════════════════════════════════════
add_title_content_slide(prs, "Project Objectives", [
    "Develop machine learning models for intelligent crop recommendation based on soil and climate data.",
    "Build an image-based plant disease detection system using feature extraction and Random Forest classification.",
    "Compare multiple ML algorithms (Random Forest, SVM, KNN, Decision Tree, Logistic Regression) and select the best performer.",
    "Create a fertilizer recommendation engine using soil nutrient analysis.",
    "Provide weather-based risk advisories and crop yield estimation.",
    "Design a user-friendly full-stack web dashboard for farmers and agricultural experts.",
])


# ═══════════════════════════════════════════════════════════════
#  SLIDE 4: Key Features
# ═══════════════════════════════════════════════════════════════
add_title_content_slide(prs, "Key Features", [
    "ML-powered crop recommendation using 7 soil/weather parameters (98.41% accuracy)",
    "Plant disease detection from leaf images using 27-feature extraction pipeline (99.00% accuracy)",
    "Fertilizer recommendation based on soil nutrient analysis (99.50% accuracy)",
    "Weather-based farm risk advisory with safety scoring",
    "Crop yield and revenue estimation with factor analysis",
    "Interactive React dashboard with glassmorphism dark theme UI",
    "MySQL database for data persistence and user management",
    "Cross-platform support (Windows + macOS + Linux) with XAMPP",
])


# ═══════════════════════════════════════════════════════════════
#  SLIDE 5: System Architecture
# ═══════════════════════════════════════════════════════════════
slide5 = prs.slides.add_slide(prs.slide_layouts[1])
slide5.placeholders[0].text = "System Architecture"
# Add architecture diagram image
body5 = slide5.placeholders[1]
# Clear the body and add image instead
tf5 = body5.text_frame
tf5.clear()
p = tf5.paragraphs[0]
p.text = ""

arch_img = '/Users/tarunshetty/Desktop/AgriSense/docs/diagrams/09_architecture_diagram.png'
if os.path.exists(arch_img):
    slide5.shapes.add_picture(arch_img, Inches(0.8), Inches(1.8), Inches(8.4), Inches(5))


# ═══════════════════════════════════════════════════════════════
#  SLIDE 6: Proposed ML Workflow
# ═══════════════════════════════════════════════════════════════
slide6 = prs.slides.add_slide(prs.slide_layouts[1])
slide6.placeholders[0].text = "Proposed ML Workflow"
body6 = slide6.placeholders[1]
tf6 = body6.text_frame
tf6.clear()
p = tf6.paragraphs[0]
p.text = ""

ml_img = '/Users/tarunshetty/Desktop/AgriSense/docs/diagrams/02_ml_pipeline.png'
if os.path.exists(ml_img):
    slide6.shapes.add_picture(ml_img, Inches(0.5), Inches(1.8), Inches(9), Inches(4.8))


# ═══════════════════════════════════════════════════════════════
#  SLIDE 7: Algorithms / Techniques
# ═══════════════════════════════════════════════════════════════
slide7 = prs.slides.add_slide(prs.slide_layouts[1])
slide7.placeholders[0].text = "Algorithms / Techniques"
body7 = slide7.placeholders[1]
tf7 = body7.text_frame
tf7.clear()

algos = [
    ("Crop Recommendation — 5 Models Compared:", True, 14),
    ("• Random Forest (n_estimators=100) → 98.41% accuracy ✅ Selected", False, 12),
    ("• Support Vector Machine (RBF kernel) → 97.27%", False, 12),
    ("• K-Nearest Neighbors (k=5) → 96.59%", False, 12),
    ("• Decision Tree → 97.05%", False, 12),
    ("• Logistic Regression → 95.23%", False, 12),
    ("", False, 8),
    ("Fertilizer Recommendation:", True, 14),
    ("• Decision Tree (max_depth=10) → 99.50% accuracy", False, 12),
    ("", False, 8),
    ("Disease Detection (Image-Based):", True, 14),
    ("• Random Forest (n_estimators=150, 27 image features) → 99.00% accuracy", False, 12),
    ("• Feature extraction: RGB stats, color ratios, entropy, texture, HSV", False, 12),
    ("", False, 8),
    ("Preprocessing: StandardScaler, LabelEncoder, Train-Test Split (80:20)", True, 11),
]

for i, (text, bold, size) in enumerate(algos):
    if i == 0:
        p = tf7.paragraphs[0]
    else:
        p = tf7.add_paragraph()
    run = p.add_run()
    run.text = text
    run.font.bold = bold
    run.font.size = Pt(size)


# ═══════════════════════════════════════════════════════════════
#  SLIDE 8: Dataset Information
# ═══════════════════════════════════════════════════════════════
slide8 = prs.slides.add_slide(prs.slide_layouts[1])
slide8.placeholders[0].text = "Dataset Information"
body8 = slide8.placeholders[1]
tf8 = body8.text_frame
tf8.clear()

features = [
    ("Crop Recommendation Dataset (2,200 samples, 22 crops):", True, 13),
    ("  N (Nitrogen): Soil nitrogen content in kg/ha (0–140)", True, 11),
    ("  P (Phosphorus): Soil phosphorus content in kg/ha (5–145)", True, 11),
    ("  K (Potassium): Soil potassium content in kg/ha (5–205)", True, 11),
    ("  temperature: Ambient temperature in °C (8–44)", True, 11),
    ("  humidity: Relative humidity percentage (14–100%)", True, 11),
    ("  ph: Soil pH value (3.5–9.9)", True, 11),
    ("  rainfall: Annual rainfall in mm (20–300)", True, 11),
    ("  label: Target crop class (22 classes: rice, wheat, cotton, etc.)", True, 11),
    ("", False, 8),
    ("Fertilizer Dataset (550 samples, 7 fertilizer types):", True, 13),
    ("  Soil Type (6 types), Crop Type (12 types), Temperature, Humidity, Moisture, N, P, K", True, 11),
    ("", False, 8),
    ("Disease Dataset (1,500 samples, 5 disease classes):", True, 13),
    ("  27 image features extracted: RGB channel stats (15), Color ratios (4), Entropy (1), Texture (3), HSV stats (4)", True, 11),
    ("  Classes: Healthy, Bacterial Blight, Leaf Spot, Rust, Powdery Mildew", True, 11),
]

for i, (text, bold, size) in enumerate(features):
    if i == 0:
        p = tf8.paragraphs[0]
    else:
        p = tf8.add_paragraph()
    run = p.add_run()
    run.text = text
    run.font.bold = bold
    run.font.size = Pt(size)


# ═══════════════════════════════════════════════════════════════
#  SLIDE 9: Expected Outcome / Results
# ═══════════════════════════════════════════════════════════════
add_title_content_slide(prs, "Expected Outcome", [
    "Accurate prediction of optimal crops based on soil composition and weather conditions (98.41% accuracy).",
    "Early detection of plant diseases from leaf images with 99.00% accuracy.",
    "Precise fertilizer recommendations reducing over/under-fertilization (99.50% accuracy).",
    "Weather-aware risk advisories helping farmers protect crops from extreme conditions.",
    "Reliable yield and revenue estimation for better financial planning.",
    "Easy-to-use web dashboard accessible on any device (Windows, macOS, Linux).",
])


# ═══════════════════════════════════════════════════════════════
#  SLIDE 10: Research Papers / Literature Survey
# ═══════════════════════════════════════════════════════════════
slide10 = prs.slides.add_slide(prs.slide_layouts[1])
slide10.placeholders[0].text = "Research Papers"
body10 = slide10.placeholders[1]
tf10 = body10.text_frame
tf10.clear()

papers = [
    ("Core Crop & Disease Prediction Papers", True, 14),
    ("", False, 6),
    ("1. Crop Recommendation System Using Machine Learning — Pudumalar et al., IEEE 2020", True, 11),
    ("   Focus: Random Forest + Soil features + Climate data → 95%+ accuracy", False, 11),
    ("", False, 6),
    ("2. Using Deep Learning for Image-Based Plant Disease Detection — Mohanty et al., 2016", True, 11),
    ("   Focus: CNN-based leaf disease detection on PlantVillage dataset → 99.35%", False, 11),
    ("", False, 6),
    ("3. Smart Fertilizer Recommendation System — Kumar & Sharma, IJERT 2021", True, 11),
    ("   Focus: Decision Tree vs Naive Bayes for fertilizer classification", False, 11),
    ("", False, 6),
    ("4. Application of Random Forest in Agriculture — van Klompenburg et al., 2020", True, 11),
    ("   Focus: RF consistently outperforms other classifiers for agricultural tabular data", False, 11),
    ("", False, 6),
    ("5. A Survey on Plant Disease Detection Techniques — Arora & Bagde, IEEE Access 2021", True, 11),
    ("   Focus: Color histograms + texture features achieve 90%+ without deep learning", False, 11),
]

for i, (text, bold, size) in enumerate(papers):
    if i == 0:
        p = tf10.paragraphs[0]
    else:
        p = tf10.add_paragraph()
    run = p.add_run()
    run.text = text
    run.font.bold = bold
    run.font.size = Pt(size)


# ═══════════════════════════════════════════════════════════════
#  SLIDE 11: Research Gaps
# ═══════════════════════════════════════════════════════════════
slide11 = prs.slides.add_slide(prs.slide_layouts[1])
slide11.placeholders[0].text = "Research Gaps"
body11 = slide11.placeholders[1]
tf11 = body11.text_frame
tf11.clear()

gaps = [
    ("Existing limitations:", True, 14),
    ("Most existing systems address only one problem (either crop OR disease, not both)", False, 12),
    ("Disease detection systems typically require GPU-based deep learning infrastructure", False, 12),
    ("Few systems provide a complete full-stack solution accessible via web browser", False, 12),
    ("No existing system combines all five modules (crop, fertilizer, disease, weather, yield)", False, 12),
    ("Limited cross-platform deployment for rural accessibility", False, 12),
    ("", False, 8),
    ("This Project Solves:", True, 14),
    ("CropSense provides an integrated decision support platform combining crop recommendation, disease detection, fertilizer advisory, weather risk scoring, and yield estimation in a single full-stack web application. It uses lightweight feature-based ML (no GPU required) with 98-99% accuracy across modules, making it deployable on standard hardware with XAMPP + Python.", False, 11),
]

for i, (text, bold, size) in enumerate(gaps):
    if i == 0:
        p = tf11.paragraphs[0]
    else:
        p = tf11.add_paragraph()
    run = p.add_run()
    run.text = text
    run.font.bold = bold
    run.font.size = Pt(size)


# ═══════════════════════════════════════════════════════════════
#  SLIDE 12: Conclusion
# ═══════════════════════════════════════════════════════════════
add_title_content_slide(prs, "Conclusion", [
    "This project combines Data Science and Machine Learning to create an intelligent agricultural decision support system for crop and disease prediction.",
    "The system achieves 98.41% accuracy for crop recommendation, 99.50% for fertilizer, and 99.00% for disease detection using scikit-learn models.",
    "The 27-feature image extraction pipeline enables disease detection without GPU-intensive deep learning.",
    "The full-stack architecture (React + Flask + MySQL) ensures accessibility across all platforms.",
    "CropSense aims to assist farmers and agricultural experts with faster, more accurate, and data-driven decision-making.",
])


# ═══════════════════════════════════════════════════════════════
#  SAVE
# ═══════════════════════════════════════════════════════════════
output_path = '/Users/tarunshetty/Desktop/AgriSense/docs/CropSense_Phase1_PPT.pptx'
prs.save(output_path)
print(f"✅ PPT saved to: {output_path}")
print(f"   Total slides: {len(prs.slides)}")

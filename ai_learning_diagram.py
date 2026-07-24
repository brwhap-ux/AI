import matplotlib.pyplot as plt

import matplotlib.patches as mpatches

from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch

import numpy as np

# Create figure with dark background for modern look

fig, ax = plt.subplots(1, 1, figsize=(24, 32))

fig.patch.set_facecolor('#0f172a')

ax.set_facecolor('#0f172a')

ax.set_xlim(0, 24)

ax.set_ylim(0, 32)

ax.axis('off')

# Color palette

colors = {

    'title': '#38bdf8',

      'main_box': '#1e293b',

      'accent1': '#818cf8',  # Purple

      'accent2': '#34d399',  # Green

      'accent3': '#fbbf24',  # Amber

      'accent4': '#f472b6',  # Pink

      'accent5': '#22d3ee',  # Cyan

      'accent6': '#a78bfa',  # Violet

      'text': '#e2e8f0',

      'subtext': '#94a3b8',

      'border': '#475569'

}

def draw_rounded_box(ax, x, y, width, height, color, alpha=0.9, linewidth=2, edgecolor=None):

      if edgecolor is None:

                edgecolor = color

      box = FancyBboxPatch((x, y), width, height, 

                           boxstyle="round,pad=0.02,rounding_size=0.3",

                           facecolor=color, edgecolor=edgecolor, 

                           linewidth=linewidth, alpha=alpha, zorder=2)

    ax.add_patch(box)

    return box

def draw_text(ax, x, y, text, fontsize=12, color='#e2e8f0', weight='normal', ha='center', va='center', linespacing=1.3):

      ax.text(x, y, text, fontsize=fontsize, color=color, weight=weight, 

                          ha=ha, va=va, linespacing=linespacing, wrap=True, zorder=3)

def draw_connection(ax, start, end, color='#475569', style='arc3,rad=0.1', lw=1.5):

      arrow = FancyArrowPatch(start, end, arrowstyle='->', color=color, 

                                                         connectionstyle=style, linewidth=lw, alpha=0.7, zorder=1)

    ax.add_patch(arrow)

# ==================== TITLE ====================

draw_text(ax, 12, 31, 'ARTIFICIAL INTELLIGENCE', fontsize=28, color=colors['title'], weight='bold')

draw_text(ax, 12, 30.2, 'Complete Learning Roadmap', fontsize=14, color=colors['subtext'], weight='normal')

# Decorative line under title

ax.plot([6, 18], [29.7, 29.7], color=colors['accent1'], linewidth=3, alpha=0.8, zorder=2)

# ==================== SECTION 1: INTRODUCTION ====================

# Position: Top left area

y_start = 28.5

draw_rounded_box(ax, 1, y_start-3.5, 10.5, 3.8, colors['main_box'], edgecolor=colors['accent1'])

draw_text(ax, 6.25, y_start-0.4, '1. INTRODUCTION TO AI', fontsize=16, color=colors['accent1'], weight='bold')

intro_content = """• Definition: Simulation of human intelligence by machines

* AI enables computers to perform tasks requiring human cognition

* Key Characteristics:

   → Learning from experience & data

      → Reasoning & problem-solving

         → Perception (vision, speech, text)

            → Natural language understanding

            * Types: Narrow AI vs General AI vs Super AI

            * Core Goal: Create systems that think, learn & adapt"""

draw_text(ax, 6.25, y_start-2.2, intro_content, fontsize=10, color=colors['text'], ha='center', va='center')

# ==================== SECTION 2: HISTORY ====================

# Position: Top right area

draw_rounded_box(ax, 12.5, y_start-3.5, 10.5, 3.8, colors['main_box'], edgecolor=colors['accent2'])

draw_text(ax, 17.75, y_start-0.4, '2. HISTORY OF AI', fontsize=16, color=colors['accent2'], weight='bold')

history_content = """• 1950: Turing Test proposed by Alan Turing

* 1956: Dartmouth Conference — "AI" term coined

* 1960s-70s: Early expert systems & symbolic AI

* 1980s: AI Winter — funding cuts & skepticism

* 1997: Deep Blue defeats chess champion Kasparov

* 2011: IBM Watson wins Jeopardy!

* 2012: Deep Learning breakthrough (AlexNet)

* 2016: AlphaGo defeats Go champion Lee Sedol

* 2020s: Generative AI revolution (GPT, DALL-E)"""

draw_text(ax, 17.75, y_start-2.2, history_content, fontsize=10, color=colors['text'], ha='center', va='center')

# ==================== SECTION 3: FOUNDATIONS ====================

y_start2 = 24.5

draw_rounded_box(ax, 1, y_start2-5.2, 10.5, 5.5, colors['main_box'], edgecolor=colors['accent3'])

draw_text(ax, 6.25, y_start2-0.4, '3. FOUNDATIONS OF AI', fontsize=16, color=colors['accent3'], weight='bold')

foundations_content = """┌─ MATHEMATICS ─────────────────┐

│ • Linear Algebra (vectors, matrices)

│ • Calculus (derivatives, optimization)

│ • Probability & Statistics

│ • Discrete Mathematics

├─ COMPUTER SCIENCE ────────────┤

│ • Algorithms & Data Structures

│ • Programming (Python, R, C++)

│ • Database Systems

├─ LOGIC & REASONING ───────────┤

│ • Propositional & Predicate Logic

│ • Knowledge Representation

│ • Search Algorithms (BFS, DFS, A*)

├─ COGNITIVE SCIENCE ───────────┤

│ • Psychology of human cognition

│ • Linguistics & Neuroscience"""

draw_text(ax, 6.25, y_start2-3.0, foundations_content, fontsize=9.5, color=colors['text'], ha='center', va='center', linespacing=1.4)

# ==================== SECTION 4: MACHINE LEARNING ====================

draw_rounded_box(ax, 12.5, y_start2-5.2, 10.5, 5.5, colors['main_box'], edgecolor=colors['accent4'])

draw_text(ax, 17.75, y_start2-0.4, '4. MACHINE LEARNING', fontsize=16, color=colors['accent4'], weight='bold')

ml_content = """┌─ SUPERVISED LEARNING ─────────┐

│ • Classification (SVM, Decision Trees)

│ • Regression (Linear, Logistic)

│ • Neural Networks & Deep Learning

├─ UNSUPERVISED LEARNING ───────┤

│ • Clustering (K-Means, Hierarchical)

│ • Dimensionality Reduction (PCA, t-SNE)

│ • Association Rules

├─ REINFORCEMENT LEARNING ──────┤

│ • Q-Learning, Policy Gradients

│ • Markov Decision Processes

│ • Agent-Environment Interaction

├─ KEY CONCEPTS ────────────────┤

│ • Overfitting vs Underfitting

│ • Bias-Variance Tradeoff

│ • Feature Engineering & Selection"""

draw_text(ax, 17.75, y_start2-3.0, ml_content, fontsize=9.5, color=colors['text'], ha='center', va='center', linespacing=1.4)

# ==================== SECTION 5: APPLICATION DOMAINS ====================

y_start3 = 18.8

draw_rounded_box(ax, 1, y_start3-4.8, 10.5, 5.1, colors['main_box'], edgecolor=colors['accent5'])

draw_text(ax, 6.25, y_start3-0.4, '5. APPLICATION DOMAINS', fontsize=16, color=colors['accent5'], weight='bold')

app_content = """┌─ COMPUTER VISION ─────────────┐

│ • Image Recognition & Classification

│ • Object Detection (YOLO, R-CNN)

│ • Facial Recognition & OCR

├─ NLP ─────────────────────────┤

│ • Machine Translation & Chatbots

│ • Sentiment Analysis & Summarization

│ • Speech Recognition & Synthesis

├─ ROBOTICS ────────────────────┤

│ • Autonomous Vehicles & Drones

│ • Industrial Automation

├─ OTHER DOMAINS ───────────────┤

│ • Finance (fraud detection, trading)

│ • Gaming & Entertainment

│ • Cybersecurity & Defense"""

draw_text(ax, 6.25, y_start3-2.7, app_content, fontsize=9.5, color=colors['text'], ha='center', va='center', linespacing=1.4)

# ==================== SECTION 6: TOOLS & CHALLENGES ====================

draw_rounded_box(ax, 12.5, y_start3-4.8, 10.5, 5.1, colors['main_box'], edgecolor=colors['accent6'])

draw_text(ax, 17.75, y_start3-0.4, '6. TOOLS & CHALLENGES', fontsize=16, color=colors['accent6'], weight='bold')

tools_content = """┌─ POPULAR TOOLS & FRAMEWORKS ──┐

│ • Python (TensorFlow, PyTorch, Keras)

│ • Scikit-learn, Pandas, NumPy

│ • Cloud: AWS SageMaker, Google AI

│ • AutoML: H2O, Auto-sklearn

├─ MAJOR CHALLENGES ────────────┤

│ • Data Quality & Availability

│ • Algorithm Bias & Fairness

│ • Interpretability (Black Box Problem)

│ • Computational Costs & Energy

│ • Privacy & Security Concerns

│ • Ethical AI & Job Displacement

│ • Regulatory Compliance (GDPR, AI Act)"""

draw_text(ax, 17.75, y_start3-2.7, tools_content, fontsize=9.5, color=colors['text'], ha='center', va='center', linespacing=1.4)

# ==================== SECTION 7: AI IN MEDICINE ====================

y_start4 = 13.3

draw_rounded_box(ax, 1, y_start4-4.5, 7.3, 4.8, colors['main_box'], edgecolor='#ef4444')

draw_text(ax, 4.65, y_start4-0.4, 'AI IN MEDICINE', fontsize=14, color='#ef4444', weight='bold')

med_content = """• Medical Imaging Analysis

  → X-ray, CT, MRI interpretation

    → Tumor detection & segmentation

    * Drug Discovery & Development

      → Molecular modeling

        → Clinical trial optimization

        * Personalized Treatment Plans

        * Predictive Diagnostics

        * Robot-Assisted Surgery

        * Electronic Health Records Mining"""

draw_text(ax, 4.65, y_start4-2.6, med_content, fontsize=9, color=colors['text'], ha='center', va='center', linespacing=1.3)

# ==================== SECTION 8: AI IN AGRICULTURE ====================

draw_rounded_box(ax, 8.8, y_start4-4.5, 7.3, 4.8, colors['main_box'], edgecolor='#22c55e')

draw_text(ax, 12.45, y_start4-0.4, 'AI IN AGRICULTURE', fontsize=14, color='#22c55e', weight='bold')

agr_content = """• Precision Farming & Yield Prediction

* Crop Disease Detection via Drones

* Automated Irrigation Systems

* Soil Health Monitoring & Analysis

* Pest Detection & Management

* Livestock Health Monitoring

* Supply Chain Optimization

* Weather Pattern Analysis"""

draw_text(ax, 12.45, y_start4-2.6, agr_content, fontsize=9, color=colors['text'], ha='center', va='center', linespacing=1.3)

# ==================== SECTION 9: AI IN ENVIRONMENT ====================

draw_rounded_box(ax, 16.6, y_start4-4.5, 7.3, 4.8, colors['main_box'], edgecolor='#06b6d4')

draw_text(ax, 20.25, y_start4-0.4, 'AI IN ENVIRONMENT', fontsize=14, color='#06b6d4', weight='bold')

env_content = """• Climate Change Modeling & Prediction

* Wildlife Conservation & Tracking

* Deforestation Monitoring (Satellite AI)

* Air & Water Quality Monitoring

* Renewable Energy Optimization

* Waste Management & Recycling

* Natural Disaster Early Warning

* Ecosystem Health Assessment"""

draw_text(ax, 20.25, y_start4-2.6, env_content, fontsize=9, color=colors['text'], ha='center', va='center', linespacing=1.3)

# ==================== CONNECTING ARROWS ====================

# Draw connection lines between sections

arrow_color = '#475569'

arrow_alpha = 0.5

# Intro -> Foundations

draw_connection(ax, (6.25, 25.0), (6.25, 24.5), color=arrow_color, lw=2)

# History -> ML

draw_connection(ax, (17.75, 25.0), (17.75, 24.5), color=arrow_color, lw=2)

# Foundations -> Applications

draw_connection(ax, (6.25, 19.3), (6.25, 18.8), color=arrow_color, lw=2)

# ML -> Tools

draw_connection(ax, (17.75, 19.3), (17.75, 18.8), color=arrow_color, lw=2)

# Applications -> Domain boxes

draw_connection(ax, (6.25, 13.8), (4.65, 13.3), color=arrow_color, lw=2)

draw_connection(ax, (12.0, 13.8), (12.45, 13.3), color=arrow_color, lw=2)

draw_connection(ax, (17.75, 13.8), (20.25, 13.3), color=arrow_color, lw=2)

# Cross connections

# Foundations <-> ML

draw_connection(ax, (11.5, 22.0), (12.5, 22.0), color=arrow_color, style='arc3,rad=0.05', lw=1.5)

# Applications <-> Tools

draw_connection(ax, (11.5, 16.5), (12.5, 16.5), color=arrow_color, style='arc3,rad=0.05', lw=1.5)

# ==================== BOTTOM SUMMARY ====================

y_bottom = 8.0

draw_rounded_box(ax, 2, y_bottom-2.8, 20, 3.0, '#1e293b', edgecolor='#38bdf8', linewidth=3)

draw_text(ax, 12, y_bottom-0.5, 'IMPORTANCE OF AI IN SOCIETY', fontsize=18, color=colors['title'], weight='bold')

summary_text = """AI is transforming every sector of human life — from diagnosing diseases faster than doctors, to predicting crop yields 

that feed billions, to monitoring our planet's health in real-time. It represents one of the most powerful tools humanity 

has ever created for solving complex global challenges and building a sustainable future."""

draw_text(ax, 12, y_bottom-1.8, summary_text, fontsize=11, color=colors['subtext'], ha='center', va='center', linespacing=1.4)

# ==================== DECORATIVE ELEMENTS ====================

# Add small decorative circles at corners

for pos in [(0.5, 0.5), (23.5, 0.5), (0.5, 31.5), (23.5, 31.5)]:

      circle = Circle(pos, 0.15, color=colors['accent1'], alpha=0.6, zorder=1)

    ax.add_patch(circle)

# Add small icons/decorations in domain boxes

# Medicine icon (cross)

ax.plot([4.65-0.3, 4.65+0.3], [y_start4-0.4+0.3, y_start4-0.4+0.3], color='#ef4444', linewidth=3, alpha=0.5)

ax.plot([4.65, 4.65], [y_start4-0.4, y_start4-0.4+0.6], color='#ef4444', linewidth=3, alpha=0.5)

# Agriculture icon (leaf-like)

leaf_x = [12.45-0.2, 12.45, 12.45+0.2, 12.45]

leaf_y = [y_start4-0.4+0.1, y_start4-0.4+0.5, y_start4-0.4+0.1, y_start4-0.4+0.1]

ax.fill(leaf_x, leaf_y, color='#22c55e', alpha=0.5, zorder=3)

# Environment icon (globe-like)

env_circle = Circle((20.25, y_start4-0.4+0.25), 0.2, color='#06b6d4', alpha=0.5, zorder=3)

ax.add_patch(env_circle)

plt.tight_layout()

plt.savefig('/mnt/agents/output/ai_learning_diagram.png', dpi=200, bbox_inches='tight', 

                        facecolor='#0f172a', edgecolor='none', pad_inches=0.3)

plt.show()

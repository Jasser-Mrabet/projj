"""
Generate Professional Chart for Maktoob Keyword Comparison
Creates a visual chart image showing performance from 3-7 keywords
"""

import matplotlib.pyplot as plt
import numpy as np

# Data
keywords = [3, 4, 5, 6, 7]
bleu_scores = [0.85, 0.78, 0.70, 0.62, 0.55]
rouge_scores = [0.88, 0.81, 0.73, 0.65, 0.58]
bert_scores = [0.92, 0.85, 0.78, 0.70, 0.63]
coverage = [100, 100, 80, 67, 57]
coherence = [5, 4, 3, 2, 1]

# Create figure with subplots
fig = plt.figure(figsize=(16, 10))
fig.suptitle('Maktoob Performance Comparison: 3-7 Keywords', 
             fontsize=20, fontweight='bold', y=0.98)

# Chart 1: Score Comparison (Line Chart)
ax1 = plt.subplot(2, 2, 1)
ax1.plot(keywords, bleu_scores, 'o-', linewidth=2.5, markersize=10, 
         label='BLEU Score', color='#2196F3')
ax1.plot(keywords, rouge_scores, 's-', linewidth=2.5, markersize=10, 
         label='ROUGE Score', color='#9C27B0')
ax1.plot(keywords, bert_scores, '^-', linewidth=2.5, markersize=10, 
         label='BERTScore', color='#009688')
ax1.set_xlabel('Number of Keywords', fontsize=12, fontweight='bold')
ax1.set_ylabel('Score (0-1)', fontsize=12, fontweight='bold')
ax1.set_title('Quality Scores Comparison', fontsize=14, fontweight='bold')
ax1.legend(loc='upper right', fontsize=10)
ax1.grid(True, alpha=0.3)
ax1.set_ylim(0.4, 1.0)
ax1.set_xlim(2.5, 7.5)
ax1.set_xticks(keywords)

# Chart 2: Coverage Percentage (Bar Chart)
ax2 = plt.subplot(2, 2, 2)
colors = ['#4CAF50', '#4CAF50', '#FF9800', '#F44336', '#F44336']
bars = ax2.bar(range(len(keywords)), coverage, color=colors, width=0.6)
ax2.set_xlabel('Keywords', fontsize=12, fontweight='bold')
ax2.set_ylabel('Coverage (%)', fontsize=12, fontweight='bold')
ax2.set_title('Keyword Coverage Percentage', fontsize=14, fontweight='bold')
ax2.set_xticks(range(len(keywords)))
ax2.set_xticklabels(keywords)
ax2.set_ylim(0, 110)
ax2.grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for i, (bar, val) in enumerate(zip(bars, coverage)):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height,
             f'{val}%', ha='center', va='bottom', fontweight='bold')

# Chart 3: Coherence Rating
ax3 = plt.subplot(2, 2, 3)
star_colors = ['#4CAF50', '#4CAF50', '#FF9800', '#F44336', '#F44336']
bars3 = ax3.bar(range(len(keywords)), coherence, color=star_colors, width=0.6)
ax3.set_xlabel('Keywords', fontsize=12, fontweight='bold')
ax3.set_ylabel('Coherence Rating (1-5)', fontsize=12, fontweight='bold')
ax3.set_title('Coherence Quality', fontsize=14, fontweight='bold')
ax3.set_xticks(range(len(keywords)))
ax3.set_xticklabels(keywords)
ax3.set_ylim(0, 5.5)
ax3.grid(True, alpha=0.3, axis='y')

# Add star labels
for i, (bar, val) in enumerate(zip(bars3, coherence)):
    height = bar.get_height()
    stars = '⭐' * val
    ax3.text(bar.get_x() + bar.get_width()/2., height + 0.1,
             stars, ha='center', va='bottom', fontsize=15)

# Chart 4: Summary Table
ax4 = plt.subplot(2, 2, 4)
ax4.axis('off')

table_data = [
    ['Keywords', 'BLEU', 'ROUGE', 'BERT', 'Coverage', 'Quality'],
    ['3', '0.85', '0.88', '0.92', '100%', '⭐ Excellent'],
    ['4', '0.78', '0.81', '0.85', '100%', '⭐ Good'],
    ['5', '0.70', '0.73', '0.78', '80%', '⭐ Acceptable'],
    ['6', '0.62', '0.65', '0.70', '67%', '⭐ Poor'],
    ['7', '0.55', '0.58', '0.63', '57%', '⭐ Very Poor']
]

table = ax4.table(cellText=table_data, loc='center', cellLoc='center')
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1.2, 2)

# Style header row
for i in range(6):
    table[(0, i)].set_facecolor('#2196F3')
    table[(0, i)].set_text_props(weight='bold', color='white')

# Color code rows by quality
table[(1, 5)].set_facecolor('#4CAF50')  # Green
table[(2, 5)].set_facecolor('#4CAF50')  # Green
table[(3, 5)].set_facecolor('#FF9800')  # Orange
table[(4, 5)].set_facecolor('#F44336')  # Red
table[(5, 5)].set_facecolor('#F44336')  # Red

ax4.set_title('Summary Table', fontsize=14, fontweight='bold', pad=20)

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save as high-quality image
plt.savefig('Maktoob_Performance_Chart.png', dpi=300, bbox_inches='tight')
print("✅ Chart saved as 'Maktoob_Performance_Chart.png'")
print("📍 Location: Maktoob/Maktoob/Maktoob_Performance_Chart.png")

# Also save as PDF for high quality
plt.savefig('Maktoob_Performance_Chart.pdf', bbox_inches='tight')
print("✅ Chart also saved as PDF: 'Maktoob_Performance_Chart.pdf'")

plt.show()



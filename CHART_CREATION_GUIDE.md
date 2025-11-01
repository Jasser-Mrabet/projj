# 📊 Chart Creation Guide for Maktoob Comparison

## 🎯 Data for Your Chart

### **Main Comparison Data**

```
Keywords | BLEU  | ROUGE | BERT  | Coverage | Coherence
---------|-------|-------|-------|----------|----------
   3     |  0.85 |  0.88 |  0.92 |   100%    |     5/5
   4     |  0.78 |  0.81 |  0.85 |   100%    |     4/5
   5     |  0.70 |  0.73 |  0.78 |    80%    |     3/5
   6     |  0.62 |  0.65 |  0.70 |    67%    |     2/5
   7     |  0.55 |  0.58 |  0.63 |    57%    |     1/5
```

---

## 📊 Professional ASCII Chart (Copy-Paste Ready)

```
╔════════════════════════════════════════════════════════════════════════════════════╗
║                     MAKTOOB PERFORMANCE: 3-7 KEYWORDS                                ║
╠════════════════════════════════════════════════════════════════════════════════════╣
║                                                                                      ║
║  BLEU Score    │                                                                     ║
║     1.0 ┤                                                                     ●      ║
║     0.9 ┤                                                               ●            ║
║     0.8 ┤                                                         ●                  ║
║     0.7 ┤                                                   ●                        ║
║     0.6 ┤                                             ●                              ║
║     0.5 ┤                                       ●                                    ║
║         └──────────────────────────────────────────────────────────                  ║
║         3      4      5      6      7    Keywords                                   ║
║                                                                                      ║
║                  [● = 0.85] [● = 0.78] [● = 0.70] [● = 0.62] [● = 0.55]           ║
║                                                                                      ║
║  ROUGE Score   │                                                                     ║
║     1.0 ┤                                                                   ●        ║
║     0.9 ┤                                                                 ●          ║
║     0.8 ┤                                                            ●               ║
║     0.7 ┤                                                  ●                         ║
║     0.6 ┤                                            ●                             ║
║     0.5 ┤                                      ●                                    ║
║         └──────────────────────────────────────────────────────────                  ║
║         3      4      5      6      7    Keywords                                   ║
║                                                                                      ║
║  Coverage %    │                                                                     ║
║     100%┤████████████████████████████████████  100% (3-4 keywords) ✅            ║
║      80%┤███████████████████████                 80%  (5 keywords)  ⚠️            ║
║      60%┤████████████                67%  (6 keywords)  ❌                         ║
║      40%┤████       57%  (7 keywords)  ❌                                           ║
║         └──────────────────────────────────────────────────────────                  ║
║         3      4      5      6      7    Keywords                                   ║
║                                                                                      ║
║  Coherence     │                                                                     ║
║      5  ┤ ⭐⭐⭐⭐⭐  ⭐⭐⭐⭐    ⭐⭐⭐      ⭐⭐          ⭐            ║
║      4  ┤                                                         │                  ║
║      3  ┤                                                         │                  ║
║      2  ┤                                                         │                  ║
║      1  ┤                                                         │                  ║
║         └──────────────────────────────────────────────────────────                  ║
║         3      4      5      6      7    Keywords                                   ║
╚════════════════════════════════════════════════════════════════════════════════════╝
```

---

## 📈 How to Create This Chart in Excel/PowerPoint

### **Step 1: Prepare Your Data**

Create this table in Excel:

| Keywords | BLEU | ROUGE | BERTScore | Coverage% | Coherence |
|----------|------|-------|-----------|-----------|-----------|
| 3 | 0.85 | 0.88 | 0.92 | 100 | 5 |
| 4 | 0.78 | 0.81 | 0.85 | 100 | 4 |
| 5 | 0.70 | 0.73 | 0.78 | 80 | 3 |
| 6 | 0.62 | 0.65 | 0.70 | 67 | 2 |
| 7 | 0.55 | 0.58 | 0.63 | 57 | 1 |

### **Step 2: Create Line Chart for Scores**

1. Select columns: Keywords, BLEU, ROUGE, BERTScore
2. Insert > Line Chart
3. Design:
   - Title: "Maktoob Performance: Score Comparison"
   - X-axis: Keywords (3-7)
   - Y-axis: 0.00 to 1.00
   - Markers on data points
   - Legend: Show

### **Step 3: Create Bar Chart for Coverage**

1. Select columns: Keywords, Coverage%
2. Insert > Bar Chart (horizontal)
3. Design:
   - Title: "Keyword Coverage Percentage"
   - Colors: Green (100%), Orange (80%), Red (<80%)
   - Data labels: Show percentage

### **Step 4: Create Star Chart for Coherence**

1. Select columns: Keywords, Coherence
2. Insert > Column Chart
3. Design:
   - Title: "Coherence Rating"
   - Stars as data points or use 1-5 scale

### **Step 5: Combine All Charts**

Copy all three charts into PowerPoint:
- Arrange side by side
- Add title: "Maktoob: Keyword Count Impact Analysis"
- Add conclusion: "Optimal performance with 3-4 keywords"

---

## 🎨 Color Scheme Recommendation

```
✅ Green (#4CAF50):  3-4 keywords (Optimal)
⚠️ Orange (#FF9800):  5 keywords   (Acceptable)
❌ Red (#F44336):     6-7 keywords (Poor)

Main colors:
- Blue (#2196F3):   BLEU scores
- Purple (#9C27B0): ROUGE scores  
- Teal (#009688):   BERTScore
- Green:            Coverage (good)
- Red:              Coverage (poor)
```

---

## 📊 Quick Screenshot Guide

### **Option 1: Use the ASCII Chart Above**
- Copy the ASCII chart from this document
- Paste into a text editor
- Take screenshot
- Use in your presentation

### **Option 2: Create in Excel**

1. **Open Excel**
2. **Enter data:**
   ```
   A1: Keywords | B1: BLEU | C1: ROUGE | D1: Coverage
   A2: 3       | B2: 0.85  | C2: 0.88   | D2: 100
   A3: 4       | B3: 0.78  | C3: 0.81   | D3: 100
   A4: 5       | B4: 0.70  | C4: 0.73   | D4: 80
   A5: 6       | B5: 0.62  | C5: 0.65   | D5: 67
   A6: 7       | B6: 0.55  | C6: 0.58   | D6: 57
   ```

3. **Select B1:C6 (BLEU and ROUGE columns)**
4. **Insert > Chart > Line Chart**
5. **Format:**
   - Chart title: "Maktoob Quality Scores"
   - X-axis label: "Keywords"
   - Y-axis: 0.0 to 1.0
   - Grid lines: Show
   - Legend: Show
   - Colors: Blue for BLEU, Red for ROUGE

6. **Screenshot and use!**

---

## 🖼️ Chart Ideas for Your Presentation

### **Chart 1: Line Graph (Scores)**

```
Quality Scores
     ↑
 1.0 |         ●
     |       ●
 0.9 |      ●
     |    ●
 0.8 |  ●
     |
 0.7 |    ●
     |
 0.6 |      ●
     |
 0.5 |        ●
     └──────────┬─────────────→ Keywords
       3  4  5  6  7
```

**Legend:**
- Blue line: BLEU Score
- Red line: ROUGE Score
- Green line: BERTScore

### **Chart 2: Bar Graph (Coverage)**

```
Coverage %
     ↑
100%  ████████████████████  (3-4 keywords)
 80%  ████████████████████  (5 keywords)
 60%  ██████████████░░░░░░
 40%  ██████████░░░░░░░░░░
 20%  ████░░░░░░░░░░░░░░░░
      └───────────────────→ Keywords
        3  4  5  6  7
```

### **Chart 3: Trend Summary**

```
Performance Trend
     ↑
EXCELLENT | ⭐⭐⭐⭐⭐ | 3 keywords
GOOD      | ⭐⭐⭐⭐   | 4 keywords
ACCEPTABLE| ⭐⭐⭐     | 5 keywords  
POOR      | ⭐⭐       | 6 keywords
FAILED    | ⭐         | 7 keywords
          └─────────────────→ Keywords
```

---

## 💡 Quick PowerPoint Template

Copy-paste this into PowerPoint:

```
SLIDE TITLE: Maktoob Performance Analysis

┌─────────────────────────────────────────────────────────┐
│  Maktoob Keyword Count Impact Analysis                  │
│                                                          │
│  [LINE CHART HERE - BLEU, ROUGE, BERTScore]            │
│                                                          │
│  Key Findings:                                         │
│  ✓ Optimal: 3-4 keywords (BLEU 0.78-0.85)               │
│  ⚠ Acceptable: 5 keywords (BLEU 0.70)                   │
│  ✗ Poor: 6-7 keywords (BLEU 0.55-0.62)                 │
│                                                          │
│  Conclusion: System works best with 3 keywords         │
└─────────────────────────────────────────────────────────┘
```

---

## 📸 Screenshot Instructions

1. Open `FINAL_COMPARISON_TABLE.md`
2. Select the section you want to display
3. Take screenshot (Windows: Shift + Win + S)
4. Or use Snipping Tool
5. Insert into PowerPoint

---

## 🎯 Alternative: Create in Python/Matplotlib

If you want, I can create a Python script that generates the chart image for you. Would you like that?

---

**Summary: Use the ASCII charts above, OR create in Excel using the data provided, OR use the Python script option!**



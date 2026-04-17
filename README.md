# FuzzyAdvisor — Academic Pathway Intelligence System

A full-stack **Mamdani Fuzzy Logic** expert system for academic advising.
Built with Python/Flask backend and an interactive dark-theme dashboard frontend.

---

## Quick Start

```bash
# Install dependencies (Flask + NumPy already in most environments)
pip install flask numpy scipy

# Run the server
python app.py

# Open in browser
http://localhost:5050
```

---

## Features

| Feature | Details |
|---|---|
| **Fuzzy Inference** | Full Mamdani pipeline — fuzzification → rules → aggregation → centroid defuzzification |
| **26 Expert Rules** | IF-THEN rules covering all parameter combinations |
| **8 Learning Pathways** | MSc AI, MSc IoT, BSc CS, MBA Tech, MSc Cybersecurity, BSc Data Science, MSc Biotech, BSc UX |
| **Domain Recommendations** | 6 academic domains scored and ranked |
| **Pathway Report** | Interest level badge, smiley recommendation, analysis paragraph |
| **Strengths & Improvements** | Auto-generated from input profile |
| **Next Steps Roadmap** | Career roles, core subjects, next qualifications |
| **Membership Function Charts** | Chart.js visualizations for all 7 MF sets |
| **Fuzzification Tab** | Per-variable membership degree breakdown |
| **Rule Base Tab** | Searchable, shows FIRED/idle status after inference |

---

## Project Structure

```
fuzzy_advisor/
├── app.py              — Flask server & API routes
├── fuzzy_engine.py     — Mamdani fuzzy logic engine (pure NumPy)
├── pathways_db.py      — Learning pathways knowledge base & domain scoring
├── templates/
│   └── index.html      — Full interactive dashboard (Chart.js)
└── requirements.txt
```

---

## Inputs (0–10 scale)

| Input | Description |
|---|---|
| Past Performance | Academic track record (GPA, grades) |
| Perceived Difficulty | How challenging the pathway seems |
| Career Opportunities | Job prospects after graduation |
| Peer & Friend Influence | Social environment pressure |
| Pathway Reputation | Institution / programme standing |
| Cost of Pathway | Financial burden |

**Output:** Student Interest / Recommendation Level  
`Very Low` → `Low` → `Moderate` → `High` → `Very High`

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/infer` | Run full fuzzy inference + pathway ranking |
| GET | `/api/pathways` | List all 8 pathways |
| GET | `/api/rules` | All 26 Mamdani rules |
| GET | `/api/mf_data` | Membership function arrays for charts |

---

## Architecture

```
Crisp Inputs (6×)
      ↓
 Fuzzification  ←  Triangular & Trapezoidal MFs
      ↓
 Rule Evaluation  ←  26 Mamdani IF-THEN Rules (AND = min)
      ↓
 Aggregation  ←  max(clipped output MFs)
      ↓
 Defuzzification  ←  Centroid method
      ↓
 Crisp Score (0–100) → Label → Analysis → Pathway Ranking
```

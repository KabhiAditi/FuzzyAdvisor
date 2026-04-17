"""
EDUC8EU Second Subsystem — Crisp Rule-Based Expert System
Paper Section: "The second subsystem...receives the output of the FLC, combines
it with other knowledge streams...and executes the crisp semantic rules in order
to generate the final recommendation for the appropriate next step."

Implements:
  1. Programme prerequisites checking (admission, English, GPA, cost gates)
  2. RIASEC Holland Code personality assessment + pathway matching
  3. Crisp recommendation engine (FLC output + prerequisites → final recommendation)
  4. Cohen's Kappa evaluation utility
"""

from dataclasses import dataclass, field
from typing import Optional

# ─── RIASEC Holland Code ──────────────────────────────────────────────────────

RIASEC_QUESTIONS = [
    {
        "id": "R",
        "label": "Realistic",
        "icon": "🔧",
        "question": "I enjoy working with tools, machines, or physical systems.",
        "description": "Hands-on, mechanical, physical",
    },
    {
        "id": "I",
        "label": "Investigative",
        "icon": "🔬",
        "question": "I enjoy analysing data, conducting research, and solving complex problems.",
        "description": "Analytical, scientific, intellectual",
    },
    {
        "id": "A",
        "label": "Artistic",
        "icon": "🎨",
        "question": "I enjoy creative work, design, writing, or expressing ideas visually.",
        "description": "Creative, expressive, imaginative",
    },
    {
        "id": "S",
        "label": "Social",
        "icon": "🤝",
        "question": "I enjoy helping, teaching, or collaborating with other people.",
        "description": "Helping, teaching, cooperative",
    },
    {
        "id": "E",
        "label": "Enterprising",
        "icon": "📈",
        "question": "I enjoy leading projects, influencing others, and entrepreneurial activities.",
        "description": "Leading, persuading, entrepreneurial",
    },
    {
        "id": "C",
        "label": "Conventional",
        "icon": "📋",
        "question": "I enjoy organising, managing data, following established procedures carefully.",
        "description": "Organised, systematic, detail-oriented",
    },
]

# Each pathway maps to its primary Holland codes (from O*NET / paper RIASEC node)
PATHWAY_RIASEC = {
    "msc_iot":    ["I", "R", "C"],   # Investigative, Realistic, Conventional
    "msc_ai":     ["I", "R", "A"],   # Investigative, Realistic, Artistic
    "bsc_cs":     ["I", "R", "C"],
    "mba_tech":   ["E", "C", "S"],   # Enterprising, Conventional, Social
    "msc_cyber":  ["I", "R", "C"],
    "bsc_data":   ["I", "C", "R"],
    "msc_biotech":["I", "R", "S"],
    "bsc_design": ["A", "S", "I"],   # Artistic, Social, Investigative
}

def compute_riasec_code(scores: dict) -> str:
    """Return top-3 Holland code string (e.g. 'IRC') from scores dict {R:7, I:9...}"""
    sorted_codes = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return "".join(c for c, _ in sorted_codes[:3])

def riasec_pathway_boost(riasec_code: str, pathway_id: str) -> float:
    """
    Return match boost [0.0, 1.0] between student's RIASEC code and pathway's codes.
    Paper: Holland code assessment is a significant node in decision tree (Fig. 10).
    """
    if not riasec_code or pathway_id not in PATHWAY_RIASEC:
        return 0.5  # neutral if not assessed
    pathway_codes = PATHWAY_RIASEC[pathway_id]
    student_codes = list(riasec_code.upper())
    # Count overlapping codes weighted by position
    score = 0.0
    weights = [1.0, 0.6, 0.3]
    for i, code in enumerate(student_codes[:3]):
        if code in pathway_codes:
            pos = pathway_codes.index(code)
            score += weights[i] * (1.0 - pos * 0.2)
    return min(1.0, score)


# ─── Programme Prerequisites ─────────────────────────────────────────────────

@dataclass
class Prerequisite:
    name: str
    description: str
    met: Optional[bool] = None
    required: bool = True      # hard gate vs soft suggestion

PATHWAY_PREREQS = {
    "msc_iot": [
        Prerequisite("english_proficiency", "English language proficiency required (IELTS ≥ 6.0)"),
        Prerequisite("undergraduate_degree", "BSc/BEng in Engineering, CS, or related field"),
        Prerequisite("gpa_threshold", "Minimum GPA of 3.0 / Second Class Honours"),
        Prerequisite("basic_programming", "Basic programming knowledge (C/Python)", required=False),
    ],
    "msc_ai": [
        Prerequisite("english_proficiency", "English language proficiency required"),
        Prerequisite("undergraduate_degree", "BSc in CS, Mathematics, or Engineering"),
        Prerequisite("gpa_threshold", "Strong GPA required (≥ 3.2 recommended)"),
        Prerequisite("mathematics_background", "Linear algebra, calculus, probability"),
    ],
    "bsc_cs": [
        Prerequisite("secondary_education", "Completed secondary/high school education"),
        Prerequisite("mathematics_aptitude", "Strong mathematics aptitude"),
        Prerequisite("english_proficiency", "English proficiency for instruction"),
    ],
    "mba_tech": [
        Prerequisite("work_experience", "Minimum 2 years professional work experience"),
        Prerequisite("undergraduate_degree", "Bachelor's degree in any discipline"),
        Prerequisite("gmat_gre", "GMAT or GRE score may be required", required=False),
        Prerequisite("english_proficiency", "Business English proficiency"),
    ],
    "msc_cyber": [
        Prerequisite("undergraduate_degree", "BSc in CS, IT, or Security-related field"),
        Prerequisite("english_proficiency", "English language proficiency required"),
        Prerequisite("gpa_threshold", "Minimum GPA of 2.8"),
        Prerequisite("networking_knowledge", "Basic networking and OS knowledge", required=False),
    ],
    "bsc_data": [
        Prerequisite("secondary_education", "Completed secondary education"),
        Prerequisite("mathematics_aptitude", "A-level/equivalent Mathematics"),
        Prerequisite("english_proficiency", "English proficiency for instruction"),
    ],
    "msc_biotech": [
        Prerequisite("undergraduate_degree", "BSc in Biology, Chemistry, or Biochemistry"),
        Prerequisite("english_proficiency", "English language proficiency required"),
        Prerequisite("gpa_threshold", "Minimum GPA of 3.0"),
        Prerequisite("lab_experience", "Laboratory experience preferred", required=False),
    ],
    "bsc_design": [
        Prerequisite("secondary_education", "Completed secondary education"),
        Prerequisite("portfolio", "Creative portfolio may be required", required=False),
        Prerequisite("english_proficiency", "English proficiency for instruction"),
    ],
}

def check_prerequisites(pathway_id: str, student_profile: dict) -> dict:
    """
    Check crisp prerequisites for a pathway against student's self-reported profile.
    Paper: 'operational and organizational aspects...admission process, course prerequisites,
    tuition fees, or language proficiency' — these are crisp inputs.
    """
    prereqs = PATHWAY_PREREQS.get(pathway_id, [])
    results = []
    hard_fail = False
    warnings = []

    eng  = student_profile.get("english_proficiency", True)
    deg  = student_profile.get("has_degree", True)
    gpa  = student_profile.get("gpa", 3.0)
    work = student_profile.get("work_experience_years", 0)
    cost_ok = student_profile.get("cost_affordable", True)

    gate_map = {
        "english_proficiency":   eng,
        "undergraduate_degree":  deg,
        "secondary_education":   True,
        "gpa_threshold":         gpa >= 2.8,
        "work_experience":       work >= 2,
        "mathematics_aptitude":  student_profile.get("has_maths", True),
        "mathematics_background":student_profile.get("has_maths", True),
        "basic_programming":     student_profile.get("has_programming", True),
        "networking_knowledge":  student_profile.get("has_networking", True),
        "lab_experience":        student_profile.get("has_lab", True),
        "gmat_gre":              True,
        "portfolio":             True,
    }

    for p in prereqs:
        met = gate_map.get(p.name, True)
        results.append({
            "name":        p.name,
            "description": p.description,
            "met":         met,
            "required":    p.required,
        })
        if p.required and not met:
            hard_fail = True
            warnings.append(f"Required: {p.description}")

    if not cost_ok:
        warnings.append("Cost of pathway may exceed budget — consider scholarships or bursaries.")

    return {
        "prerequisites":  results,
        "all_met":        not hard_fail,
        "hard_fail":      hard_fail,
        "warnings":       warnings,
        "pass_count":     sum(1 for r in results if r["met"]),
        "total_count":    len(results),
    }


# ─── Crisp Expert System (Second Subsystem) ──────────────────────────────────

# Recommendation codes mirroring paper's decision tree leaf nodes
REC_CODES = {
    "extremely_positive": {"label": "Extremely Positive",  "emoji": "😁", "color": "#06b6d4"},
    "very_positive":      {"label": "Very Positive",       "emoji": "😊", "color": "#22c55e"},
    "positive":           {"label": "Positive",            "emoji": "🙂", "color": "#84cc16"},
    "slightly_positive":  {"label": "Slightly Positive",   "emoji": "😐", "color": "#eab308"},
    "slightly_negative":  {"label": "Slightly Negative",   "emoji": "😕", "color": "#f97316"},
    "negative":           {"label": "Negative",            "emoji": "😟", "color": "#ef4444"},
}

def run_expert_system(
    fuzzy_score: float,
    pathway_id: str,
    prereq_result: dict,
    riasec_boost: float,
    student_profile: dict,
) -> dict:
    """
    Second subsystem: takes FLC output (interest degree) + crisp knowledge →
    produces final personalised recommendation.

    Paper Rule A/B pattern:
    IF interest_degree IS (high|very_high)
       AND prerequisites ARE met
       AND riasec_code MATCHES pathway
    THEN recommendation = POSITIVE
    ELSE recommendation = NEGATIVE (with reason)
    """
    interest_label = (
        "very_high" if fuzzy_score >= 75 else
        "high"      if fuzzy_score >= 55 else
        "moderate"  if fuzzy_score >= 35 else
        "low"       if fuzzy_score >= 20 else
        "very_low"
    )

    prereqs_met = prereq_result["all_met"]
    warnings    = prereq_result["warnings"]
    hard_fail   = prereq_result["hard_fail"]

    # Crisp IF-THEN rules (paper second subsystem)
    if   interest_label == "very_high" and prereqs_met and riasec_boost >= 0.6:
        rec_code = "extremely_positive"
    elif interest_label in ("very_high", "high") and prereqs_met and riasec_boost >= 0.4:
        rec_code = "very_positive"
    elif interest_label in ("very_high", "high") and prereqs_met:
        rec_code = "positive"
    elif interest_label in ("high", "moderate") and prereqs_met and riasec_boost >= 0.5:
        rec_code = "positive"
    elif interest_label == "moderate" and prereqs_met:
        rec_code = "slightly_positive"
    elif interest_label in ("high", "very_high") and not prereqs_met:
        rec_code = "slightly_positive"    # good interest but prereqs incomplete
    elif interest_label in ("moderate", "low") and not prereqs_met:
        rec_code = "slightly_negative"
    elif interest_label == "low":
        rec_code = "slightly_negative"
    else:
        rec_code = "negative"

    # Hard fail override (paper: negative recommendation if conditions not fulfilled)
    if hard_fail and interest_label in ("low", "very_low"):
        rec_code = "negative"

    rec_info = REC_CODES[rec_code]

    # Generate analysis paragraph (paper style: "My analysis: I strongly recommend...")
    analysis = _generate_analysis(
        rec_code, fuzzy_score, interest_label, prereqs_met,
        riasec_boost, warnings, student_profile, pathway_id
    )

    return {
        "rec_code":       rec_code,
        "label":          rec_info["label"],
        "emoji":          rec_info["emoji"],
        "color":          rec_info["color"],
        "sentiment":      f"{rec_info['label']} recommendation!",
        "analysis":       analysis["paragraph"],
        "strengths":      analysis["strengths"],
        "improvements":   analysis["improvements"],
        "next_step_hint": analysis["next_step"],
        "prereq_warnings":warnings,
    }


def _generate_analysis(rec_code, score, interest_label, prereqs_met,
                       riasec_boost, warnings, profile, pathway_id):
    pp   = profile.get("past_performance", 5)
    diff = profile.get("perceived_difficulty", 5)
    co   = profile.get("career_opportunities", 5)
    pi   = profile.get("peer_influence", 5)
    rep  = profile.get("reputation", 5)
    cost = profile.get("cost", 5)

    # Pathway name lookup
    names = {
        "msc_iot":"MSc in Modern Communication Systems and IoT",
        "msc_ai":"MSc in Artificial Intelligence and Machine Learning",
        "bsc_cs":"BSc in Computer Science and Software Engineering",
        "mba_tech":"MBA in Technology Management and Innovation",
        "msc_cyber":"MSc in Cybersecurity and Digital Forensics",
        "bsc_data":"BSc in Data Science and Analytics",
        "msc_biotech":"MSc in Biotechnology and Bioinformatics",
        "bsc_design":"BSc in UX/UI Design and Human-Computer Interaction",
    }
    pw_name = names.get(pathway_id, "this learning pathway")

    strengths, improvements = [], []

    # Strengths
    if pp >= 7:   strengths.append("Strong academic performance record")
    if co >= 7:   strengths.append("High perceived career opportunities")
    if rep >= 7:  strengths.append("High reputation pathway — recognised institution")
    if pi >= 7:   strengths.append("Positive peer network and social support")
    if diff <= 4: strengths.append("Pathway difficulty aligns with your profile")
    if cost <= 4: strengths.append("Financial cost is manageable")
    if riasec_boost >= 0.6: strengths.append("Personality profile strongly matches this pathway")
    elif riasec_boost >= 0.4: strengths.append("Personality profile partially aligns with pathway")
    if prereqs_met: strengths.append("All programme prerequisites satisfied")

    # Improvements
    if pp <= 3:   improvements.append("Academic performance should be improved before applying")
    if co <= 3:   improvements.append("Research career outcomes more before committing")
    if rep <= 3:  improvements.append("Consider exploring higher-reputation programmes")
    if pi <= 3:   improvements.append("Limited peer influence — seek academic community")
    if diff >= 8: improvements.append("High difficulty may pose a challenge — prepare accordingly")
    if cost >= 8: improvements.append("High cost — explore scholarships or financial aid")
    if riasec_boost < 0.3: improvements.append("Your personality profile suggests a different domain may suit better")
    if not prereqs_met:
        for w in warnings[:2]: improvements.append(w)

    # Analysis paragraph (mirroring paper Fig. 8 style)
    if rec_code in ("extremely_positive", "very_positive"):
        paragraph = (
            f"I strongly recommend that you follow the <strong>{pw_name}</strong>. "
            f"You satisfy the conditions of success for this learning pathway — "
            f"your academic performance, interest degree, personality profile, and "
            f"programme requirements and prerequisites are well aligned."
        )
        next_step = "Proceed with your application — review admission deadlines and prepare your documents."
    elif rec_code == "positive":
        paragraph = (
            f"I recommend the <strong>{pw_name}</strong> for your academic profile. "
            f"Your interest level and career goals align well with the programme. "
            f"Minor preparation in some areas would further strengthen your candidacy."
        )
        next_step = "Begin your application while addressing any gaps noted in the improvements section."
    elif rec_code == "slightly_positive":
        paragraph = (
            f"The <strong>{pw_name}</strong> is achievable for you, "
            f"but careful preparation is advised before applying. "
            f"Focus on the improvement areas below to strengthen your profile."
        )
        next_step = "Build your profile over the next 6-12 months before applying."
    elif rec_code == "slightly_negative":
        paragraph = (
            f"Pursuing the <strong>{pw_name}</strong> at this stage presents notable challenges. "
            f"There are gaps in prerequisites and/or a lower-than-recommended interest level. "
            f"Consider foundational preparation programmes first."
        )
        next_step = "Explore bridging programmes or foundation courses to strengthen your profile."
    else:
        paragraph = (
            f"Based on your current profile, the <strong>{pw_name}</strong> is not the optimal choice at this time. "
            f"Critical prerequisites are unmet and interest alignment is insufficient. "
            f"We recommend reassessing your goals and exploring alternative pathways."
        )
        next_step = "Reassess pathway choice and consider alternative programmes better suited to your profile."

    return {
        "paragraph": paragraph, "strengths": strengths,
        "improvements": improvements, "next_step": next_step,
    }


# ─── Cohen's Kappa Evaluation ─────────────────────────────────────────────────

def cohens_kappa(system_labels: list, advisor_labels: list) -> dict:
    """
    Compute Cohen's Kappa (Equation 4 from paper) between system and advisor ratings.
    system_labels, advisor_labels: lists of "positive"/"negative" strings.
    Paper used this with 124 student cases and 5 academic advisors.
    Returns κ, P(a), P(e), agreement table.
    """
    assert len(system_labels) == len(advisor_labels), "Lists must be same length"
    n = len(system_labels)
    if n == 0:
        return {"kappa": 0.0, "pa": 0.0, "pe": 0.0, "n": 0}

    tp = sum(1 for s, a in zip(system_labels, advisor_labels) if s == "positive" and a == "positive")
    tn = sum(1 for s, a in zip(system_labels, advisor_labels) if s == "negative" and a == "negative")
    fp = sum(1 for s, a in zip(system_labels, advisor_labels) if s == "positive" and a == "negative")
    fn = sum(1 for s, a in zip(system_labels, advisor_labels) if s == "negative" and a == "positive")

    pa = (tp + tn) / n
    p_sys_pos  = (tp + fp) / n
    p_sys_neg  = (tn + fn) / n
    p_adv_pos  = (tp + fn) / n
    p_adv_neg  = (tn + fp) / n
    pe = p_sys_pos * p_adv_pos + p_sys_neg * p_adv_neg

    kappa = (pa - pe) / (1 - pe) if (1 - pe) != 0 else 1.0

    strength = (
        "Almost perfect" if kappa >= 0.81 else
        "Substantial"    if kappa >= 0.61 else
        "Moderate"       if kappa >= 0.41 else
        "Fair"           if kappa >= 0.21 else
        "Slight"
    )

    return {
        "kappa": round(kappa, 4), "pa": round(pa, 4), "pe": round(pe, 4),
        "n": n, "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "strength": strength,
        "agreement_pct": round(pa * 100, 1),
    }

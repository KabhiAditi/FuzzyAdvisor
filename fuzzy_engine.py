"""
Mamdani Fuzzy Inference Engine — EDUC8EU-aligned (Iatrellis et al., 2022)
Paper: J. Comput. Educ. https://doi.org/10.1007/s40692-022-00232-0

Improvements over v1:
  - Per-variable linguistic terms matching paper Table 3
  - Trapezoidal MF parameters from paper Figure 7
  - 32 rules: 24 paper-validated (Table 4) + 8 expert extensions
  - COG defuzzification (Equation 3 from paper)
"""

import numpy as np

def trapmf(x, a, b, c, d):
    x = np.asarray(x, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        left  = np.where(b != a, (x-a)/(b-a), np.where(x>=b, 1.0, 0.0))
        right = np.where(d != c, (d-x)/(d-c), np.where(x<=c, 1.0, 0.0))
    return np.clip(np.minimum(left, right), 0, 1)

def trimf(x, a, b, c):
    return trapmf(x, a, b, b, c)

U     = np.linspace(0, 10, 1000)
U_out = np.linspace(0, 100, 1000)

# Paper Table 3 + Figure 7 MF parameters
INPUT_MF_PARAMS = {
    "past_performance": {
        "poor":      (0.0, 0.0,  3.0,  4.5),
        "fair":      (3.3, 5.0,  5.0,  6.8),
        "good":      (5.3, 7.0,  7.0,  8.8),
        "very_good": (7.6, 9.0, 10.0, 10.0),
    },
    "perceived_difficulty": {
        "hard":    (0.0, 0.0, 3.0,  5.0),
        "average": (3.0, 5.0, 5.0,  7.0),
        "easy":    (5.0, 7.0, 10.0, 10.0),
    },
    "career_opportunities": {
        "few":  (0.0, 0.0, 3.0,  5.0),
        "some": (3.0, 5.0, 5.0,  7.0),
        "many": (5.0, 7.0, 10.0, 10.0),
    },
    "peer_influence": {
        "low":     (0.0, 0.0, 3.0,  5.0),
        "average": (3.0, 5.0, 5.0,  7.0),
        "high":    (5.0, 7.0, 10.0, 10.0),
    },
    "reputation": {
        "low":      (0.0, 0.0, 3.0,  5.0),
        "moderate": (3.0, 5.0, 5.0,  7.0),
        "high":     (5.0, 7.0, 10.0, 10.0),
    },
    "cost": {
        "low":      (0.0, 0.0, 3.0,  5.0),
        "moderate": (3.0, 5.0, 5.0,  7.0),
        "high":     (5.0, 7.0, 10.0, 10.0),
    },
}

TERM_DISPLAY = {
    "poor":"Poor","fair":"Fair","good":"Good","very_good":"Very Good",
    "hard":"Hard","average":"Average","easy":"Easy",
    "few":"Few","some":"Some","many":"Many",
    "low":"Low","moderate":"Moderate","high":"High",
    "very_low":"Very Low","very_high":"Very High",
}

VAR_DISPLAY = {
    "past_performance":     "Past Performance",
    "perceived_difficulty": "Perceived Difficulty of Learning Pathway",
    "career_opportunities": "Perceived Career Opportunities",
    "peer_influence":       "Friends & Peers in Learning Pathway",
    "reputation":           "Reputation of Learning Pathway",
    "cost":                 "Cost of Learning Pathway",
}

VAR_SLIDER_HINTS = {
    "past_performance":     ["Poor", "Fair", "Good", "Very Good"],
    "perceived_difficulty": ["Easy", "Average", "Hard"],
    "career_opportunities": ["Few", "Some", "Many"],
    "peer_influence":       ["Low", "Average", "High"],
    "reputation":           ["Low", "Moderate", "High"],
    "cost":                 ["Low", "Moderate", "High"],
}

def get_input_mfs():
    result = {}
    for var, terms in INPUT_MF_PARAMS.items():
        result[var] = {label: trapmf(U, *p) for label, p in terms.items()}
    return result

def get_output_mfs():
    return {
        "very_low":  trapmf(U_out,  0,  0, 10, 25),
        "low":       trimf (U_out, 10, 25, 40),
        "moderate":  trimf (U_out, 30, 50, 70),
        "high":      trimf (U_out, 60, 75, 90),
        "very_high": trapmf(U_out, 75, 90,100,100),
    }

def fuzzify(inputs):
    input_mfs = get_input_mfs()
    fuzz = {}
    for var, crisp in inputs.items():
        if var not in input_mfs:
            continue
        idx = int(np.clip(crisp/10*(len(U)-1), 0, len(U)-1))
        fuzz[var] = {label: float(arr[idx]) for label, arr in input_mfs[var].items()}
    return fuzz

# 32 rules: R01-R24 paper-validated (Table 4), R25-R32 expert extensions
RULES = [
    # Paper rules R01-R24
    ({"reputation": "low"}, "low"),                                                          # R01
    ({"past_performance": "poor", "perceived_difficulty": "hard"}, "very_low"),              # R02
    ({"past_performance": "poor", "cost": "high"}, "very_low"),                              # R03
    ({"past_performance": "poor", "career_opportunities": "few"}, "very_low"),               # R04
    ({"past_performance": "fair", "perceived_difficulty": "hard"}, "low"),                   # R05
    ({"past_performance": "fair", "cost": "high"}, "low"),                                   # R06
    ({"past_performance": "good", "reputation": "moderate"}, "moderate"),                    # R07
    ({"past_performance": "good", "career_opportunities": "some"}, "moderate"),              # R08
    ({"past_performance": "good", "peer_influence": "average"}, "moderate"),                 # R09
    ({"past_performance": "good", "reputation": "high"}, "high"),                            # R10
    ({"past_performance": "good", "career_opportunities": "many"}, "high"),                  # R11
    ({"past_performance": "very_good", "reputation": "high"}, "very_high"),                  # R12
    ({"peer_influence": "high", "perceived_difficulty": "average"}, "moderate"),             # R13 [Table 4]
    ({"peer_influence": "average", "perceived_difficulty": "easy"}, "moderate"),             # R14
    ({"peer_influence": "low", "perceived_difficulty": "hard"}, "low"),                      # R15
    ({"reputation": "moderate", "perceived_difficulty": "easy"}, "moderate"),                # R16
    ({"reputation": "moderate", "past_performance": "very_good"}, "high"),                   # R17 [Table 4]
    ({"reputation": "high", "past_performance": "good"}, "high"),                            # R18
    ({"past_performance": "very_good", "peer_influence": "high"}, "very_high"),              # R19 [Table 4]
    ({"past_performance": "very_good", "career_opportunities": "many"}, "very_high"),        # R20
    ({"past_performance": "very_good", "perceived_difficulty": "easy"}, "very_high"),        # R21
    ({"past_performance": "very_good", "cost": "low"}, "very_high"),                         # R22
    ({"cost": "high", "perceived_difficulty": "hard"}, "low"),                               # R23
    ({"cost": "high", "perceived_difficulty": "easy"}, "very_low"),                          # R24 [Table 4]
    # Expert extensions R25-R32
    ({"reputation": "high", "career_opportunities": "many"}, "very_high"),                   # R25
    ({"reputation": "low", "career_opportunities": "few"}, "very_low"),                      # R26
    ({"peer_influence": "high", "reputation": "high"}, "high"),                              # R27
    ({"peer_influence": "low", "reputation": "low"}, "low"),                                 # R28
    ({"past_performance": "good", "cost": "low"}, "high"),                                   # R29
    ({"past_performance": "fair", "career_opportunities": "some"}, "moderate"),              # R30
    ({"past_performance": "good", "perceived_difficulty": "easy", "peer_influence": "high"}, "very_high"),  # R31
    ({"past_performance": "fair", "peer_influence": "average", "reputation": "moderate"}, "moderate"),      # R32
]

PAPER_RULE_COUNT = 24
TOTAL_RULES = len(RULES)

def evaluate_rules(fuzz):
    result = []
    for idx, (antecedents, consequent) in enumerate(RULES, 1):
        strengths = [fuzz.get(v, {}).get(t, 0.0) for v, t in antecedents.items()]
        activation = float(min(strengths)) if strengths else 0.0
        result.append({
            "rule_id": idx, "activation": activation,
            "consequent": consequent, "fired": activation > 0.0,
            "antecedents": antecedents, "paper_rule": idx <= PAPER_RULE_COUNT,
        })
    return result

def aggregate_and_defuzz(rules):
    out_mfs = get_output_mfs()
    aggregated = np.zeros(len(U_out))
    term_activations = {}
    for r in rules:
        if not r["fired"]: continue
        s, t = r["activation"], r["consequent"]
        aggregated = np.maximum(aggregated, np.minimum(out_mfs[t], s))
        term_activations[t] = max(term_activations.get(t, 0.0), s)
    denom = float(np.sum(aggregated))
    crisp = float(np.sum(U_out * aggregated) / denom) if denom > 0 else 50.0
    return {
        "crisp_score": round(crisp, 2), "aggregated": aggregated.tolist(),
        "term_activations": term_activations,
        "fired_count": sum(1 for r in rules if r["fired"]),
    }

def recommend_label(s):
    return "Very Low" if s<20 else "Low" if s<40 else "Moderate" if s<60 else "High" if s<80 else "Very High"

def recommend_color(s):
    return "#ef4444" if s<20 else "#f97316" if s<40 else "#eab308" if s<60 else "#22c55e" if s<80 else "#06b6d4"

def run_inference(inputs):
    fuzz   = fuzzify(inputs)
    rules  = evaluate_rules(fuzz)
    result = aggregate_and_defuzz(rules)
    score  = result["crisp_score"]
    label  = recommend_label(score)
    color  = recommend_color(score)
    input_mfs = get_input_mfs()
    mf_data = {}
    for var in inputs:
        if var not in input_mfs: continue
        mf_data[var] = {
            "universe": U.tolist()[::10],
            "terms": {t: a.tolist()[::10] for t,a in input_mfs[var].items()},
            "crisp_value": inputs[var], "memberships": fuzz.get(var,{}),
        }
    out_mfs = get_output_mfs()
    return {
        "score": score, "label": label, "color": color, "fuzz": fuzz,
        "fired_count": result["fired_count"], "term_activations": result["term_activations"],
        "mf_data": mf_data,
        "output_chart": {
            "universe": U_out.tolist()[::5],
            "terms": {t: m.tolist()[::5] for t,m in out_mfs.items()},
            "aggregated": result["aggregated"][::5], "crisp_score": score,
        },
        "rules_total": TOTAL_RULES, "paper_rules": PAPER_RULE_COUNT,
        "all_rules": rules, "var_display": VAR_DISPLAY,
        "term_display": TERM_DISPLAY, "slider_hints": VAR_SLIDER_HINTS,
    }

if __name__ == "__main__":
    test = {"past_performance":7.5,"perceived_difficulty":4.0,
            "career_opportunities":8.0,"peer_influence":6.5,"reputation":7.0,"cost":3.0}
    r = run_inference(test)
    print(f"Score: {r['score']} → {r['label']}")
    print(f"Fired: {r['fired_count']}/{r['rules_total']} ({r['paper_rules']} paper-validated)")
    for rule in r["all_rules"]:
        if rule["fired"]:
            print(f"  {'[P]' if rule['paper_rule'] else '[E]'} R{rule['rule_id']:02d} α={rule['activation']:.3f} → {rule['consequent']}")

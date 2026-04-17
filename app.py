from flask import Flask, render_template, request, jsonify
from fuzzy_engine import (run_inference, RULES, get_input_mfs, get_output_mfs,
                          U, U_out, PAPER_RULE_COUNT, TOTAL_RULES,
                          VAR_DISPLAY, TERM_DISPLAY, VAR_SLIDER_HINTS, INPUT_MF_PARAMS)
from pathways_db import PATHWAYS, DOMAINS, score_domains, rank_pathways, generate_analysis
from expert_system import (run_expert_system, check_prerequisites, cohens_kappa,
                            RIASEC_QUESTIONS, PATHWAY_PREREQS, compute_riasec_code,
                            riasec_pathway_boost)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/infer", methods=["POST"])
def infer():
    data = request.get_json()
    pathway_id = data.get("pathway_id") or None
    riasec_scores = data.get("riasec_scores", {})   # {R:score, I:score, ...}
    student_profile = data.get("student_profile", {})  # crisp prerequisites

    inputs = {k: max(0.0, min(10.0, float(data.get(k, 5)))) for k in
              ["past_performance","perceived_difficulty","career_opportunities",
               "peer_influence","reputation","cost"]}

    # Merge slider values into student_profile for prerequisite checking
    student_profile.update(inputs)

    # Stage 1: Fuzzy Logic Controller
    fuzzy_result = run_inference(inputs)
    score = fuzzy_result["score"]

    # RIASEC processing
    riasec_code = ""
    riasec_boosts = {}
    if riasec_scores:
        riasec_code = compute_riasec_code(riasec_scores)
        riasec_boosts = {pw["id"]: riasec_pathway_boost(riasec_code, pw["id"]) for pw in PATHWAYS}

    # Pathway ranking (with RIASEC boost)
    domain_scores    = score_domains(inputs)
    ranked_pathways  = rank_pathways(inputs, score, riasec_boosts)
    top_pathway      = ranked_pathways[0]
    selected         = next((p for p in ranked_pathways if p["id"] == pathway_id), top_pathway)

    # Stage 2: Expert System — prerequisites + crisp rules
    prereq_result = check_prerequisites(selected["id"], student_profile)
    r_boost = riasec_pathway_boost(riasec_code, selected["id"]) if riasec_code else 0.5
    expert_result = run_expert_system(score, selected["id"], prereq_result, r_boost, student_profile)

    # Legacy analysis for compatibility
    legacy_analysis = generate_analysis(inputs, score, fuzzy_result["label"], selected)

    return jsonify({
        **fuzzy_result,
        "selected_pathway":  selected,
        "top_pathway":       top_pathway,
        "ranked_pathways":   ranked_pathways[:6],
        "domain_scores":     domain_scores,
        "domains":           DOMAINS,
        # Expert system outputs
        "expert":            expert_result,
        "prereq":            prereq_result,
        "riasec_code":       riasec_code,
        "riasec_boost":      round(r_boost, 3),
        "riasec_boosts":     {k: round(v, 3) for k, v in riasec_boosts.items()},
        # Legacy
        "analysis":          legacy_analysis,
    })


@app.route("/api/pathways")
def get_pathways():
    return jsonify(PATHWAYS)


@app.route("/api/riasec_questions")
def get_riasec():
    return jsonify(RIASEC_QUESTIONS)


@app.route("/api/rules")
def get_rules():
    rule_list = []
    for i, (antecedents, consequent) in enumerate(RULES, 1):
        conditions = " AND ".join(
            f"{VAR_DISPLAY.get(var, var)} is {TERM_DISPLAY.get(term, term)}"
            for var, term in antecedents.items()
        )
        rule_list.append({
            "id": i, "if": conditions,
            "then": f"Interest is {TERM_DISPLAY.get(consequent, consequent)}",
            "consequent": consequent,
            "paper_rule": i <= PAPER_RULE_COUNT,
        })
    return jsonify(rule_list)


@app.route("/api/mf_data")
def mf_data():
    input_mfs  = get_input_mfs()
    output_mfs = get_output_mfs()
    return jsonify({
        "universe": U.tolist()[::10],
        "output_universe": U_out.tolist()[::5],
        "inputs": {var: {t: a.tolist()[::10] for t, a in terms.items()} for var, terms in input_mfs.items()},
        "output": {t: a.tolist()[::5] for t, a in output_mfs.items()},
        "var_display": VAR_DISPLAY,
        "term_display": TERM_DISPLAY,
        "mf_params": {var: {t: list(p) for t, p in terms.items()} for var, terms in INPUT_MF_PARAMS.items()},
    })


@app.route("/api/kappa", methods=["POST"])
def kappa_eval():
    data = request.get_json()
    system   = data.get("system_labels", [])
    advisors = data.get("advisor_labels", [])
    result = cohens_kappa(system, advisors)
    return jsonify(result)


@app.route("/api/decision_tree/<pathway_id>")
def decision_tree(pathway_id):
    """Return the decision tree structure for a given pathway (paper Fig.10/11)."""
    trees = {
        "msc_iot": {
            "label": "MSc Communication Systems & IoT",
            "nodes": [
                {"id":"root","label":"Student Knowledge & IT Skills","type":"check",
                 "yes":"interest","no":{"id":"neg1","label":"Negative Recommendation","type":"negative","code":"SCITM_4_Negative"}},
                {"id":"interest","label":"Interest Degree","type":"decision",
                 "high":{"id":"riasec","label":"Holland Code (RIASEC)","type":"riasec",
                   "match":{"id":"pos1","label":"Positive Recommendation","type":"positive","code":"SCITM_1_Extremely_Positive"},
                   "nomatch":{"id":"pos2","label":"Positive Recommendation","type":"positive","code":"SCITM_6_Very_Positive"}},
                 "low":{"id":"neg2","label":"Negative Recommendation","type":"negative","code":"SCITM_7_Slightly_Negative"}},
            ]
        },
        "msc_ai": {
            "label": "MSc AI & Machine Learning",
            "nodes": [
                {"id":"root","label":"Mathematics & Programming Background","type":"check",
                 "yes":"interest","no":{"id":"neg1","label":"Negative Recommendation","type":"negative","code":"SCAI_4_Negative"}},
                {"id":"interest","label":"Interest Degree","type":"decision",
                 "high":{"id":"pos1","label":"Positive Recommendation","type":"positive","code":"SCAI_1_Extremely_Positive"},
                 "low":{"id":"neg2","label":"Negative Recommendation","type":"negative","code":"SCAI_7_Slightly_Negative"}},
            ]
        },
    }
    default = {
        "label": next((p["title"] for p in PATHWAYS if p["id"]==pathway_id), pathway_id),
        "nodes": [
            {"id":"root","label":"Prerequisites & Knowledge Check","type":"check",
             "yes":"interest","no":{"id":"neg1","label":"Negative Recommendation","type":"negative","code":"NEG_4"}},
            {"id":"interest","label":"Interest Degree (FLC Output)","type":"decision",
             "high":{"id":"riasec","label":"Personality Profile (RIASEC)","type":"riasec",
               "match":{"id":"pos1","label":"Positive Recommendation","type":"positive","code":"POS_1_Extremely_Positive"},
               "nomatch":{"id":"pos2","label":"Positive Recommendation","type":"positive","code":"POS_6_Very_Positive"}},
             "low":{"id":"neg2","label":"Negative Recommendation","type":"negative","code":"NEG_7"}},
        ]
    }
    return jsonify(trees.get(pathway_id, default))


if __name__ == "__main__":
    app.run(debug=True, port=5050)

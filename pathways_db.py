"""Pathways knowledge base — 8 learning pathways with full metadata."""

DOMAINS = {
    "technology": {"label":"Technology & Engineering","icon":"⚙️","color":"#00d4ff","description":"Computing, engineering, and digital systems"},
    "business":   {"label":"Business & Management",   "icon":"📈","color":"#22c55e","description":"Strategy, finance, and leadership"},
    "science":    {"label":"Pure Sciences & Research", "icon":"🔬","color":"#a78bfa","description":"Fundamental research and natural sciences"},
    "creative":   {"label":"Creative & Design Arts",   "icon":"🎨","color":"#f59e0b","description":"Design thinking, media, and visual arts"},
    "social":     {"label":"Social Sciences",          "icon":"🌍","color":"#34d399","description":"Psychology, economics, and public policy"},
    "health":     {"label":"Health & Life Sciences",   "icon":"🏥","color":"#f87171","description":"Medicine, biotech, and clinical sciences"},
}

PATHWAYS = [
    {
        "id":"msc_iot","title":"MSc in Modern Communication Systems and Internet of Things",
        "short":"MSc Communication Systems & IoT","domain":"technology",
        "difficulty":"high","cost_level":"medium","career_score":9.2,
        "duration":"2 years","level":"Postgraduate",
        "tags":["IoT","5G","Embedded Systems","Wireless Networks","Edge Computing"],
        "roles":["IoT Architect","Network Engineer","Embedded Developer","Telecom Specialist"],
        "next_steps":["PhD in Communication Engineering","5G/6G Research Specialisation","Cisco/Ericsson Certifications","R&D at Nokia/Huawei/Qualcomm"],
        "subjects":["Digital Signal Processing","Wireless Protocols","Embedded C/RTOS","Cloud-IoT Platforms","Network Security"],
        "description":"Research-intensive programme covering next-gen communication architectures, IoT ecosystems, and smart device networks.",
        "admission_process":"Application + transcripts + personal statement + English test (IELTS ≥ 6.0)",
        "min_students": 15,
    },
    {
        "id":"msc_ai","title":"MSc in Artificial Intelligence and Machine Learning",
        "short":"MSc AI & Machine Learning","domain":"technology",
        "difficulty":"very_high","cost_level":"high","career_score":9.8,
        "duration":"2 years","level":"Postgraduate",
        "tags":["Deep Learning","NLP","Computer Vision","MLOps","AI Ethics"],
        "roles":["ML Engineer","Data Scientist","AI Researcher","NLP Specialist"],
        "next_steps":["PhD in AI/Computational Intelligence","Google Brain/DeepMind Research","TensorFlow/PyTorch Certifications","AI Startup Founding"],
        "subjects":["Neural Networks","Reinforcement Learning","Statistics & Probability","Big Data Engineering","Bayesian Methods"],
        "description":"Advanced programme for building intelligent systems using state-of-the-art ML architectures and data pipelines.",
        "admission_process":"Strong BSc + mathematics background + coding test + interview",
        "min_students": 20,
    },
    {
        "id":"bsc_cs","title":"BSc in Computer Science and Software Engineering",
        "short":"BSc Computer Science","domain":"technology",
        "difficulty":"medium","cost_level":"medium","career_score":9.0,
        "duration":"4 years","level":"Undergraduate",
        "tags":["Algorithms","Web Dev","Databases","OS","Software Architecture"],
        "roles":["Software Engineer","Full Stack Developer","DevOps Engineer","Cloud Architect"],
        "next_steps":["MSc in AI or Cybersecurity","AWS/Azure Cloud Certifications","Open Source Contributions","FAANG Software Engineering Roles"],
        "subjects":["Data Structures & Algorithms","Operating Systems","Database Management","Web Technologies","Software Testing"],
        "description":"Comprehensive foundation in computing, programming paradigms, and modern software development practices.",
        "admission_process":"A-level/equivalent qualifications, mathematics required",
        "min_students": 30,
    },
    {
        "id":"mba_tech","title":"MBA in Technology Management and Innovation",
        "short":"MBA Technology Management","domain":"business",
        "difficulty":"medium","cost_level":"very_high","career_score":8.5,
        "duration":"2 years","level":"Postgraduate",
        "tags":["Product Management","Tech Strategy","Innovation","Venture Capital","Agile"],
        "roles":["Product Manager","CTO","Tech Consultant","Innovation Director"],
        "next_steps":["C-Suite Leadership Roles","Venture Capital/Angel Investing","Executive MBA Top-Ups","Startup Founding"],
        "subjects":["Corporate Finance","Technology Strategy","Design Thinking","Leadership","Digital Transformation"],
        "description":"Bridges technical expertise with business strategy — ideal for engineers transitioning into leadership and product roles.",
        "admission_process":"2+ years work experience, undergraduate degree, possibly GMAT/GRE",
        "min_students": 25,
    },
    {
        "id":"msc_cyber","title":"MSc in Cybersecurity and Digital Forensics",
        "short":"MSc Cybersecurity","domain":"technology",
        "difficulty":"high","cost_level":"medium","career_score":9.3,
        "duration":"2 years","level":"Postgraduate",
        "tags":["Ethical Hacking","Forensics","Zero Trust","Cryptography","SOC"],
        "roles":["Security Analyst","Penetration Tester","CISO","Forensics Investigator"],
        "next_steps":["CISSP/CEH/OSCP Certifications","Government Intelligence Agencies","PhD in Cyber Defence","Cybersecurity Consulting"],
        "subjects":["Network Security","Malware Analysis","Incident Response","Cryptography","Legal & Compliance"],
        "description":"Prepares professionals to defend digital infrastructure, investigate breaches, and architect zero-trust security frameworks.",
        "admission_process":"BSc in CS/IT/Security + English test + interview for advanced topics",
        "min_students": 15,
    },
    {
        "id":"bsc_data","title":"BSc in Data Science and Analytics",
        "short":"BSc Data Science","domain":"science",
        "difficulty":"medium","cost_level":"medium","career_score":8.8,
        "duration":"3 years","level":"Undergraduate",
        "tags":["Statistics","Python","Visualisation","SQL","Business Intelligence"],
        "roles":["Data Analyst","BI Developer","Statistician","Research Analyst"],
        "next_steps":["MSc in AI/Machine Learning","Power BI/Tableau Certifications","Industry Analytics Roles","PhD in Statistics"],
        "subjects":["Statistical Modelling","Python & R","Machine Learning Basics","Data Visualisation","Database Systems"],
        "description":"Combines statistical theory with practical data engineering to extract actionable insights from complex datasets.",
        "admission_process":"A-level/equivalent including Mathematics",
        "min_students": 25,
    },
    {
        "id":"msc_biotech","title":"MSc in Biotechnology and Bioinformatics",
        "short":"MSc Biotechnology","domain":"health",
        "difficulty":"high","cost_level":"high","career_score":8.2,
        "duration":"2 years","level":"Postgraduate",
        "tags":["Genomics","Drug Discovery","CRISPR","Computational Biology","Clinical Trials"],
        "roles":["Bioinformatics Analyst","Research Scientist","Clinical Data Manager","Genomics Specialist"],
        "next_steps":["PhD in Molecular Biology","Pharmaceutical Industry Roles","Regulatory Affairs Certifications","Biotech Startup Founding"],
        "subjects":["Molecular Biology","Genomics","Python for Bioinformatics","Clinical Research Methods","Proteomics"],
        "description":"Merges biological sciences with computational methods to drive breakthroughs in medicine and genetic engineering.",
        "admission_process":"BSc in Biology/Chemistry/Biochemistry + English test",
        "min_students": 10,
    },
    {
        "id":"bsc_design","title":"BSc in UX/UI Design and Human-Computer Interaction",
        "short":"BSc UX/UI Design","domain":"creative",
        "difficulty":"low","cost_level":"medium","career_score":8.0,
        "duration":"3 years","level":"Undergraduate",
        "tags":["User Research","Figma","Prototyping","Accessibility","Design Systems"],
        "roles":["UX Designer","Product Designer","UI Engineer","Design Lead"],
        "next_steps":["Google UX Design Certification","MSc in Human-Computer Interaction","Portfolio at Top Design Studios","Design Director at Tech Companies"],
        "subjects":["Design Thinking","Typography & Layout","User Research Methods","Interaction Design","Front-End Basics"],
        "description":"Trains designers to craft intuitive, accessible, and beautiful digital experiences through research-driven processes.",
        "admission_process":"Secondary education + portfolio submission (recommended)",
        "min_students": 20,
    },
]

def score_domains(inputs):
    pp=inputs["past_performance"]; diff=inputs["perceived_difficulty"]
    co=inputs["career_opportunities"]; pi=inputs["peer_influence"]
    rep=inputs["reputation"]; cost=inputs["cost"]
    return sorted({
        "technology": (0.30*pp + 0.25*co + 0.15*rep + 0.15*(10-diff*0.5) + 0.10*(10-cost) + 0.05*pi)/10*100,
        "business":   (0.20*pp + 0.25*co + 0.20*pi + 0.10*rep + 0.15*(10-diff) + 0.10*(10-cost*0.5))/10*100,
        "science":    (0.35*pp + 0.20*diff + 0.20*co + 0.15*rep + 0.05*(10-cost) + 0.05*pi)/10*100,
        "creative":   (0.15*pp + 0.30*pi + 0.20*(10-diff) + 0.15*co + 0.10*rep + 0.10*(10-cost))/10*100,
        "social":     (0.20*pp + 0.25*pi + 0.20*co + 0.15*rep + 0.10*(10-diff) + 0.10*(10-cost))/10*100,
        "health":     (0.30*pp + 0.25*co + 0.20*rep + 0.10*(10-diff*0.3) + 0.10*(10-cost*0.3) + 0.05*pi)/10*100,
    }.items(), key=lambda x: x[1], reverse=True)

def rank_pathways(inputs, fuzzy_score, riasec_boosts=None):
    pp=inputs["past_performance"]; diff=inputs["perceived_difficulty"]
    co=inputs["career_opportunities"]; pi=inputs["peer_influence"]
    rep=inputs["reputation"]; cost=inputs["cost"]
    dm={"low":2,"medium":5,"high":7,"very_high":9}
    ranked=[]
    for pw in PATHWAYS:
        pd=dm[pw["difficulty"]]; pc=dm[pw["cost_level"]]
        base = (
            0.22*(10-abs(pp-pd)*0.5) +
            0.20*co*(pw["career_score"]/10) +
            0.18*rep*0.9 +
            0.15*(10-abs(cost-pc)*0.4) +
            0.10*pi*0.5 +
            0.08*(fuzzy_score/100)*pd +
            0.07*pp
        )
        riasec_b = (riasec_boosts or {}).get(pw["id"], 0.5)
        match_pct = min(99.9, max(10.0, base * 1.8 + riasec_b * 8))
        ranked.append({**pw, "match_score": round(match_pct, 1)})
    return sorted(ranked, key=lambda x: x["match_score"], reverse=True)

def generate_analysis(inputs, fuzzy_score, label, top_pathway):
    """Legacy compatibility — main analysis now in expert_system.py"""
    score = fuzzy_score
    if score >= 80:
        emoji = "😁"; sentiment = "Extremely positive recommendation!"
        rec_line = f"I strongly recommend that you follow the <strong>{top_pathway['title']}</strong>. You satisfy the conditions of success for this learning pathway (personality, interest degree, program requirements and prerequisites)."
    elif score >= 60:
        emoji = "🙂"; sentiment = "Positive recommendation!"
        rec_line = f"You have a good fit for the <strong>{top_pathway['title']}</strong>. Your profile aligns well with the core requirements. Some preparation in perceived difficulty areas would further strengthen your application."
    elif score >= 40:
        emoji = "😐"; sentiment = "Moderate recommendation — preparation advised."
        rec_line = f"The <strong>{top_pathway['title']}</strong> is achievable for you, but requires deliberate preparation. Focus on improving academic performance and reducing cost barriers before enrolling."
    elif score >= 20:
        emoji = "😕"; sentiment = "Low recommendation — significant effort required."
        rec_line = f"Pursuing <strong>{top_pathway['title']}</strong> at this stage presents challenges. Consider foundational programmes first, or seek mentorship to bridge skill gaps before applying."
    else:
        emoji = "😟"; sentiment = "Not recommended at this time."
        rec_line = f"Your current profile does not strongly align with <strong>{top_pathway['title']}</strong>. We recommend exploring foundational pathways and building your academic profile first."
    pp=inputs["past_performance"]; diff=inputs["perceived_difficulty"]
    co=inputs["career_opportunities"]; pi=inputs["peer_influence"]
    rep=inputs["reputation"]; cost=inputs["cost"]
    strengths,improvements=[],[]
    if pp>=7: strengths.append("Strong academic performance")
    elif pp<=3: improvements.append("Academic performance needs strengthening")
    if co>=7: strengths.append("Strong career-orientation")
    elif co<=3: improvements.append("Career focus should be clarified")
    if rep>=7: strengths.append("Values institutional quality")
    if pi>=7: strengths.append("Positive peer network influence")
    elif pi<=3: improvements.append("Limited peer support environment")
    if diff<=4: strengths.append("Pathway difficulty is manageable")
    elif diff>=8: improvements.append("High perceived difficulty may be a barrier")
    if cost<=4: strengths.append("Financial burden is low")
    elif cost>=8: improvements.append("High cost may be a financial challenge")
    return {"emoji":emoji,"sentiment":sentiment,"rec_line":rec_line,"strengths":strengths,"improvements":improvements}

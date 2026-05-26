from utils.constants import (
    SYMPTOMS,
    CRITICAL_KEYWORDS,
    VULNERABLE_GROUPS,
    ENVIRONMENTAL_RISKS
)


def calculate_severity(text):

    score = 0

    matched_symptoms = []
    matched_risks = []

    # =========================
    # SYMPTOM DETECTION
    # =========================

    for symptom, keywords in SYMPTOMS.items():

        for keyword in keywords:

            if keyword in text:

                matched_symptoms.append(symptom)
                score += 1
                break

    # =========================
    # VULNERABLE GROUPS
    # =========================

    for group in VULNERABLE_GROUPS:

        if group in text:

            matched_risks.append(group)
            score += 1
            break

    # =========================
    # ENVIRONMENTAL RISKS
    # =========================

    for risk in ENVIRONMENTAL_RISKS:

        if risk in text:

            matched_risks.append(risk)
            score += 1
            break

    # =========================
    # CRITICAL KEYWORDS
    # =========================

    for keyword in CRITICAL_KEYWORDS:

        if keyword in text:

            score = 5
            matched_risks.append(keyword)
            break

    # Max score = 5
    score = min(score, 5)

    return {
        "severity": score,
        "symptoms": matched_symptoms,
        "risks": matched_risks
    }
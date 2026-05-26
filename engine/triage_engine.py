from engine.preprocessing import clean_text
from engine.severity import calculate_severity
from engine.explainability import generate_explanation

from utils.helpers import extract_location


def process_report(report_text):

    # =========================
    # CLEAN TEXT
    # =========================

    cleaned_text = clean_text(report_text)

    # =========================
    # EXTRACT LOCATION
    # =========================

    location = extract_location(cleaned_text)

    # =========================
    # CALCULATE SEVERITY
    # =========================

    result = calculate_severity(cleaned_text)

    severity = result["severity"]

    # =========================
    # VERDICT
    # =========================

    if severity >= 4:

        verdict = "DANGER"

    else:

        verdict = "NORMAL"

    # =========================
    # CONFIDENCE
    # =========================

    confidence = min(
        50 + (severity * 10),
        95
    )

    # =========================
    # EXPLANATION
    # =========================

    explanation = generate_explanation(result)

    return {

        "report_text": report_text,

        "cleaned_text": cleaned_text,

        "severity": severity,

        "verdict": verdict,

        "confidence": confidence,

        "location": location,

        "symptoms": result["symptoms"],

        "risks": result["risks"],

        "explanation": explanation
    }
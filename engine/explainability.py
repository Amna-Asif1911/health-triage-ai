def generate_explanation(result):

    explanation = []

    # Symptoms
    if result["symptoms"]:

        explanation.append(
            f"Detected symptoms: {', '.join(result['symptoms'])}"
        )

    # Risks
    if result["risks"]:

        explanation.append(
            f"Detected risks: {', '.join(result['risks'])}"
        )

    explanation.append(
        f"Final Severity Score: {result['severity']}/5"
    )

    return explanation
def soap_agent(text):

    text_lower = text.lower()

    subjective = f"Patient reports: {text.strip()}"
    objective = "Vitals not provided"

    # ✅ More intelligent clinical reasoning

    if "diarrhea" in text_lower or "stomach" in text_lower:
        assessment = "Possible gastrointestinal infection"
        plan = "Recommend hydration, monitor symptoms, and further tests if needed"

    elif "infection" in text_lower:
        assessment = "Possible infection"
        plan = "Prescribe appropriate medication and monitor progress"

    elif "fever" in text_lower:
        assessment = "Possible infection"
        plan = "Prescribe medication, rest, and hydration"

    # ✅ NEW: handle drug-only cases (VERY IMPORTANT)
    elif "taking" in text_lower or "medication" in text_lower:
        assessment = "Ongoing medication therapy"
        plan = "Continue current medication and monitor patient condition"

    else:
        assessment = "Further evaluation required"
        plan = "Recommend diagnostic tests and clinical assessment"

    return {
        "S": subjective,
        "O": objective,
        "A": assessment,
        "P": plan
    }
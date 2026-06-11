import csv

def load_icd():
    data = []
    with open("data/icd10codes.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            data.append(row)
    return data

ICD_DB = load_icd()

def icd_agent(text):

    text = text.lower()

    # ✅ Define meaningful clinical keywords
    keywords = ["infection", "fever", "diarrhea", "stomach", "pain"]

    # ✅ If no clinical keyword → return UNKNOWN
    if not any(word in text for word in keywords):
        return {
            "code": "UNKNOWN",
            "desc": "No matching diagnosis found"
        }

    # ✅ Try to match relevant ICD descriptions
    for row in ICD_DB:
        try:
            code = row[2]
            description = row[3].lower()

            # ✅ Match only meaningful keywords
            for word in keywords:
                if word in text and word in description:
                    return {
                        "code": code,
                        "desc": row[3]
                    }

        except:
            continue

    # ✅ Default fallback
    return {
        "code": "UNKNOWN",
        "desc": "No matching diagnosis found"
    }

def cpt_agent(text):

    text_lower = text.lower()

    if "infection" in text_lower:
        return "99213 - Office visit for evaluation and management"

    elif "consultation" in text_lower:
        return "99202 - New patient consultation"

    elif "follow up" in text_lower:
        return "99211 - Follow-up visit"

    else:
        return "00000 - General consultation"
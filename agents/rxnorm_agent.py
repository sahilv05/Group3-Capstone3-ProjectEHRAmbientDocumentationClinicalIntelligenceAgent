import requests

RX_BASE = "https://rxnav.nlm.nih.gov/REST"

def rxnorm_agent(text):

    words = text.split()

    for word in words:
        try:
            url = f"{RX_BASE}/rxcui.json"
            params = {"name": word}

            r = requests.get(url, params=params)
            data = r.json()

            rxcui = data.get("idGroup", {}).get("rxnormId", [])

            if rxcui:
                return {
                    "drug": word,
                    "rxcui": rxcui[0]
                }

        except:
            continue

    return {
        "drug": "Not detected",
        "rxcui": "N/A"
    }

def rxclass_agent(rxcui):

    try:
        url = "https://rxnav.nlm.nih.gov/REST/rxclass/class/byRxcui.json"
        params = {"rxcui": rxcui}

        r = requests.get(url, params=params)
        data = r.json()

        classes = data.get("rxclassDrugInfoList", {}).get("rxclassDrugInfo", [])

        if classes:
            return classes[0]["rxclassMinConceptItem"]["className"]

    except:
        pass

    return "Not available"
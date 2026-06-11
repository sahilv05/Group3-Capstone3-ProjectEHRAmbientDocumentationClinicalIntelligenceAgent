def fhir_agent(soap, icd):

    fhir_record = {
        "resourceType": "Encounter",
        "status": "finished",

        "condition": {
            "coding": [
                {
                    "system": "ICD-10",
                    "code": icd["code"],
                    "display": icd["desc"]
                }
            ]
        },

        "soap_notes": {
            "subjective": soap["S"],
            "objective": soap["O"],
            "assessment": soap["A"],
            "plan": soap["P"]
        }
    }

    return fhir_record


import requests

def send_to_fhir_server(fhir_record):

    try:
        url = "http://hapi.fhir.org/baseR4/Encounter"
        response = requests.post(url, json=fhir_record)

        if response.status_code in [200, 201]:
            return "✅ Sent to FHIR server"
        else:
            return "⚠️ Failed to send"

    except:
        return "⚠️ FHIR server unreachable"
import os
import requests
from dotenv import load_dotenv

load_dotenv()

UMLS_API_KEY = os.getenv("UMLS_API_KEY")
BASE = "https://uts-ws.nlm.nih.gov/rest"
VERSION = "current"

# def umls_agent(text):

#     try:
#         url = f"{BASE}/search/{VERSION}"
#         params = {
#             "string": text,
#             "apiKey": UMLS_API_KEY
#         }

#         r = requests.get(url, params=params)
#         data = r.json()

#         results = data.get("result", {}).get("results", [])

#         if results:
#             return {
#                 "CUI": results[0]["ui"],
#                 "concept": results[0]["name"]
#             }

#     except:
#         pass

#     return {
#         "CUI": "N/A",
#         "concept": "Not found"
#     }

def umls_agent(text):

    try:
        url = f"{BASE}/search/{VERSION}"
        params = {
            "string": text,
            "apiKey": UMLS_API_KEY
        }

        r = requests.get(url, params=params)
        data = r.json()

        results = data.get("result", {}).get("results", [])

        if results:
            cui = results[0]["ui"]
            name = results[0]["name"]

            return {
                "CUI": cui,
                "concept": name,
                "definition": f"Clinical concept related to {name}"
            }

    except:
        pass

    return {
        "CUI": "N/A",
        "concept": "Not found",
        "definition": "Not available"
    }
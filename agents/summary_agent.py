def summary_agent(soap):

    return f"""
Patient Summary:

{soap['S']}
Diagnosis: {soap['A']}
Plan: {soap['P']}
"""
import uuid
import time

from agents.soap_agent import soap_agent
from agents.icd_agent import icd_agent
from agents.umls_agent import umls_agent
from agents.rxnorm_agent import rxnorm_agent
from agents.summary_agent import summary_agent
from agents.fhir_agent import fhir_agent, send_to_fhir_server
from agents.icd_agent import cpt_agent
from agents.rxnorm_agent import rxclass_agent

# def run_system(text):

#     start = time.time()
#     trace_id = str(uuid.uuid4())

#     soap = soap_agent(text)
#     icd = icd_agent(soap["A"])
#     umls = umls_agent(text)
#     drug = rxnorm_agent(text)
#     rxclass = rxclass_agent(drug["rxcui"])
#     summary = summary_agent(soap)
#     fhir = fhir_agent(soap, icd)
#     fhir_status = send_to_fhir_server(fhir)
#     cpt = cpt_agent(text)

#     latency = round(time.time() - start, 3)

#     return {
#         "trace_id": trace_id,
#         "status": "SUCCESS",
#         "soap": soap,
#         "icd": icd,
#         "umls": umls,
#         "drug": drug,
#         "rxclass": rxclass,
#         "summary": summary,
#         "fhir": fhir,
#         "fhir_status": fhir_status,
#         "cpt": cpt,
#         "latency": latency,
#         "agents_used": [
#             "SOAP Agent",
#             "ICD Agent",
#             "UMLS Agent",
#             "RxNorm Agent",
#             "RxClass Agent",
#             "Summary Agent",
#             "FHIR Agent",
#             "CPT Agent",
#         ]
#     }

def run_system(text):

    start = time.time()
    trace_id = str(uuid.uuid4())

    timings = {}

    # ✅ SOAP
    t = time.time()
    soap = soap_agent(text)
    timings["SOAP"] = round(time.time() - t, 4)

    # ✅ ICD
    t = time.time()
    icd = icd_agent(soap["A"])
    timings["ICD"] = round(time.time() - t, 4)

    # ✅ CPT
    t = time.time()
    cpt = cpt_agent(text)
    timings["CPT"] = round(time.time() - t, 4)

    # ✅ UMLS
    t = time.time()
    umls = umls_agent(text)
    timings["UMLS"] = round(time.time() - t, 4)

    # ✅ RxNorm
    t = time.time()
    drug = rxnorm_agent(text)
    timings["RxNorm"] = round(time.time() - t, 4)

    # ✅ RxClass
    t = time.time()
    rxclass = rxclass_agent(drug["rxcui"])
    timings["RxClass"] = round(time.time() - t, 4)

    # ✅ Summary
    t = time.time()
    summary = summary_agent(soap)
    timings["Summary"] = round(time.time() - t, 4)

    # ✅ FHIR
    t = time.time()
    fhir = fhir_agent(soap, icd)
    timings["FHIR"] = round(time.time() - t, 4)

    # ✅ FHIR SEND
    t = time.time()
    fhir_status = send_to_fhir_server(fhir)
    timings["FHIR_SEND"] = round(time.time() - t, 4)

    latency = round(time.time() - start, 4)

    # ✅ STRUCTURED TRACE
    trace = {
        "trace_id": trace_id,
        "status": "SUCCESS",
        "latency": latency,
        "agents": [
            "SOAP Agent",
            "ICD Agent",
            "CPT Agent",
            "UMLS Agent",
            "RxNorm Agent",
            "RxClass Agent",
            "Summary Agent",
            "FHIR Agent"
        ],
        "step_timings": timings
    }

    return {
        "trace": trace,
        "soap": soap,
        "icd": icd,
        "umls": umls,
        "drug": drug,
        "rxclass": rxclass,
        "summary": summary,
        "fhir": fhir,
        "fhir_status": fhir_status,
        "cpt": cpt
    }
## 🧠 Architecture Design

---

## 📌 System Overview

The solution is a multi-agent AI system designed for healthcare documentation automation.  

It converts doctor–patient conversations into structured clinical notes, maps them to standardized codes, identifies medical concepts, and simulates integration with an EHR system.

---

## 🔁 End-to-End Workflow

### Input Layer
- Text input OR voice input (SpeechRecognition)

### Processing Pipeline
Input (Voice/Text)
↓
SOAP Agent
↓
ICD Agent
↓
CPT Agent
↓
UMLS Agent
↓
RxNorm Agent
↓
RxClass Agent
↓
Summary Agent
↓
FHIR Agent
↓
Observability (Trace + Metrics)

## 🏗️ Architecture Flow

         ┌──────────────┐
         │   User Input │
         │ (Text/Voice)│
         └──────┬───────┘
                ↓
        ┌───────────────┐
        │  SOAP Agent   │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │  ICD Agent    │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │  CPT Agent    │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │ UMLS Agent    │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │ RxNorm Agent  │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │ RxClass Agent │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │ Summary Agent │
        └──────┬────────┘
               ↓
        ┌───────────────┐
        │  FHIR Agent   │
        └──────┬────────┘
               ↓
       ┌──────────────────┐
       │ Observability    │
       │ (Trace, Metrics) │
       └──────────────────┘


## 🧩 Core Components

### ✅ SOAP Agent
- Converts unstructured text into structured SOAP format:
  - Subjective
  - Objective
  - Assessment
  - Plan

---

### ✅ ICD Agent
- Maps diagnosis to ICD-10 codes
- Uses CSV-based dataset (RAG-style retrieval)
- Includes logic to avoid incorrect mappings

---

### ✅ CPT Agent
- Generates CPT codes based on clinical context
- Implements rule-based mapping

---

### ✅ UMLS Agent
- Uses UMLS API for clinical concept identification
- Extracts:
  - CUI (Concept Unique Identifier)
  - Medical concept name
- Includes fallback logic

---

### ✅ RxNorm Agent
- Detects medications from input text
- Maps to standardized RXCUI codes

---

### ✅ RxClass Agent
- Retrieves drug classification using RxClass API
- Adds therapeutic context (e.g., antidiabetic drugs)

---

### ✅ Summary Agent
- Generates patient-friendly summary
- Combines SOAP outputs into readable format

---

### ✅ FHIR Agent
- Generates FHIR-compliant JSON (Encounter resource)
- Embeds SOAP notes and ICD codes
- Simulates API push to HAPI FHIR server
- Returns execution status (Sent / Failed)

---

## 🎤 Voice Agent

- Uses SpeechRecognition library
- Captures microphone input
- Converts speech → text
- Integrated with Streamlit UI

---

## 🧠 RAG (Retrieval-Augmented Generation)

- Implemented using ICD CSV dataset
- Keyword-based retrieval
- Simulates embedding-based lookup
- Can be extended to vector databases (Pinecone)

---

## 🔍 Observability (MLflow-style)

### Features:

- ✅ Unique Trace ID per request  
- ✅ Execution Status (Success/Failure)  
- ✅ Total Latency Tracking  
- ✅ Agent Execution List  
- ✅ Step-wise Timing Metrics  

### Example:


SOAP: 0.0003
ICD: 0.0002
UMLS: 2.13
RxNorm: 13.08
FHIR_SEND: 1.59

---

## 📊 Data Flow Summary

| Stage | Input | Output |
|------|------|--------|
| SOAP | Text | Structured notes |
| ICD | Diagnosis | ICD code |
| CPT | Text | CPT code |
| UMLS | Text | CUI + concept |
| RxNorm | Text | RXCUI |
| RxClass | RXCUI | Drug class |
| Summary | SOAP | Patient summary |
| FHIR | SOAP + ICD | JSON record |

---

## 🏥 EHR Integration

- FHIR JSON aligns with:
  - Encounter resource
  - Condition coding
- Supports integration with:
  - HAPI FHIR server
  - REST APIs

---

## 🔐 Security & Compliance

- API keys managed using `.env` file  
- No sensitive health data stored  
- Designed with healthcare interoperability standards  

---

## 🚀 Scalability & Extension

System can be extended with:

- GCP deployment (Cloud Run / Kubernetes)
- LangGraph orchestration
- Vector DB (Pinecone / Weaviate)
- Real-time speech streaming
- MLflow / Langfuse integration

---

## 🏆 Summary

This architecture demonstrates:

- ✅ Multi-agent design  
- ✅ Clinical intelligence  
- ✅ Real-world API integrations  
- ✅ EHR interoperability (FHIR)  
- ✅ Observability & traceability  

---

🔥 **Enterprise-ready Healthcare AI Architecture**
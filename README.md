# 🏥 EHR Ambient Documentation Clinical Intelligence Agent

## 👥 Team Members

- Pratik Sharma
- Rachakonda Satya Kameswara Rao
- Ravi Prasanna Sukumar
- Ravindra Chippada
- Sahil Verma

## 📌 Overview

This project implements an AI-powered Clinical Intelligence Agent that converts doctor–patient conversations into structured medical documentation.

The system integrates clinical intelligence, coding, and EHR simulation using a multi-agent architecture.

---

## 🎯 Objective

To reduce physician documentation burden by automating:

- Clinical note generation (SOAP)
- Diagnosis coding (ICD & CPT)
- Drug normalization (RxNorm)
- EHR integration (FHIR)

---

## 🧠 System Architecture

Pipeline:

Voice/Text Input  
→ SOAP Agent  
→ ICD Agent  
→ CPT Agent  
→ UMLS Agent  
→ RxNorm Agent  
→ RxClass Agent  
→ Summary Agent  
→ FHIR Agent  
→ Observability (Trace & Metrics)

---

## ⚙️ Features

✅ Voice Input (Speech Recognition)  
✅ SOAP Note Generation (S/O/A/P)  
✅ ICD-10 Code Mapping  
✅ CPT Code Generation  
✅ UMLS Concept Identification  
✅ RxNorm Drug Detection  
✅ RxClass Drug Categorization  
✅ Patient Summary Generation  
✅ FHIR EHR Integration (JSON + API Simulation)  
✅ Observability (Trace ID, Latency, Step Timings)

---

## 📂 Project Structure

capstone_project/
├── agents/
│ ├── soap_agent.py
│ ├── icd_agent.py
│ ├── umls_agent.py
│ ├── rxnorm_agent.py
│ ├── summary_agent.py
│ ├── fhir_agent.py
├── data/
│ └── icd10codes.csv
├── main.py
├── app.py
├── requirements.txt
├── .env
├── README.md

---

## 🚀 How to Run

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt

2️⃣ Add UMLS API Key
Create .env file:
UMLS_API_KEY=key to be pasted
3️⃣ Run Application
streamlit run app.py

🎤 Voice Input

Click "🎤 Use Voice Input"
Speak your medical query
System converts speech → text → processes it
🧪 Sample Inputs
Patient has fever and is taking metformin

Patient has diarrhea

Patient is taking amoxicillin for infection

📊 Sample Output

SOAP Notes ✅
ICD Code ✅
CPT Code ✅
UMLS Concept ✅
Drug RXCUI ✅
Drug Class ✅
Patient Summary ✅
FHIR Record ✅
Trace & Observability ✅

🧬 Clinical Intelligence
The system provides:

Symptom-based diagnosis inference
Drug detection and classification
Clinical terminology mapping (UMLS)
Multi-agent reasoning pipeline

🏥 FHIR Integration

Generates FHIR-compatible JSON (Encounter resource)
Embeds SOAP + ICD data
Simulates API push to HAPI FHIR server
Displays execution status (Sent / Failed)

🔍 Observability (MLflow‑Style)
The system includes structured tracing:

Trace ID
Execution Status
Total Latency
Agent Execution Flow
Step-wise Timings

🧠 AI & RAG Design

ICD mapping implemented using retrieval-based logic (RAG-style)
Multi-agent orchestration simulates LangGraph pipeline
Modular and scalable architecture

🛠️ Tech Stack

Python
Streamlit (UI)
SpeechRecognition (Voice Input)
UMLS API
RxNorm + RxClass API
CSV-based RAG (ICD-10)
REST APIs (FHIR simulation)

✅ Enterprise Feature Simulation
This project demonstrates enterprise-grade concepts:

✅ Voice Agent (Speech-to-Text)
✅ Multi-Agent Orchestration
✅ Coding Engine (ICD + CPT)
✅ Clinical Intelligence (UMLS + RxNorm + RxClass)
✅ EHR Integration (FHIR)
✅ Observability (Tracing, Metrics)

⚠️ Notes

UMLS API requires license approval (1–3 days)
Fallback logic ensures system works without API
FHIR integration is simulated for demo purposes
Voice input requires microphone access

🏆 Conclusion
This project demonstrates a complete AI-powered healthcare documentation system with:

Multi-agent intelligence
Real-world API integrations
Clinical reasoning
Enterprise-style architecture


```

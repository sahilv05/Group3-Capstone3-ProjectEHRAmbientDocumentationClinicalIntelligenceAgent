import streamlit as st
import speech_recognition as sr
from main import run_system

# ✅ Initialize session state
if "query" not in st.session_state:
    st.session_state.query = ""

def voice_input():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        st.info("🎤 Listening... Speak now")
        audio = r.listen(source)

        try:
            text = r.recognize_google(audio)
            return text
        except:
            return "Could not understand audio"

st.title("🏥 Clinical Intelligence Agent")

# ✅ Use session_state value
query = st.text_area("Enter medical conversation:", value=st.session_state.query)

# ✅ Voice button FIXED
if st.button("🎤 Use Voice Input"):
    voice_text = voice_input()
    st.session_state.query = voice_text   # ✅ SAVE IT
    st.success(f"Recognized: {voice_text}")

# ✅ Run button FIXED
if st.button("Run"):

    if st.session_state.query:

        res = run_system(st.session_state.query)
        # SOAP
        # st.subheader("🧾 SOAP NOTE")
        # soap = res["soap"]

        # st.write("Subjective:", soap["S"])
        # st.write("Objective:", soap["O"])
        # st.write("Assessment:", soap["A"])
        # st.write("Plan:", soap["P"])
        st.subheader("🧾 SOAP NOTE")
        soap = res["soap"]

        st.markdown(f"""
        **Subjective:**  
        {soap['S']}

        **Objective:**  
        {soap['O']}

        **Assessment:**  
        {soap['A']}

        **Plan:**  
        {soap['P']}
        """)

        # ICD
        # st.subheader("🧠 ICD CODE")
        # st.write(res["icd"]["code"], "-", res["icd"]["desc"])
        # st.subheader("📊 CPT CODE")
        # st.write(res["cpt"])

        st.subheader("🧠 CODING")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**ICD Code**")
            st.write(res["icd"]["code"], "-", res["icd"]["desc"])

        with col2:
            st.markdown("**CPT Code**")
            st.write(res["cpt"])

        # UMLS
        # st.subheader("🧬 UMLS CONCEPT")
        # st.write("CUI:", res["umls"]["CUI"])
        # st.write("Concept:", res["umls"]["concept"])
        # st.write("Definition:", res["umls"]["definition"])



        # RxNorm
        # st.subheader("💊 DRUG INFO")
        # st.write("Drug:", res["drug"]["drug"])
        # st.write("RXCUI:", res["drug"]["rxcui"])
        # st.subheader("💊 DRUG CLASS")
        # st.write(res["rxclass"])

        st.subheader("🧬 CLINICAL INTELLIGENCE")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**UMLS Concept**")
            st.write("CUI:", res["umls"]["CUI"])
            st.write("Concept:", res["umls"]["concept"])
            st.write("Definition:", res["umls"]["definition"])

        with col2:
            st.markdown("**Drug Information**")
            st.write("Drug:", res["drug"]["drug"])
            st.write("RXCUI:", res["drug"]["rxcui"])
            st.write("Class:", res["rxclass"])


        # Summary
        # st.subheader("👤 SUMMARY")
        # st.write(res["summary"])
        st.subheader("👤 PATIENT SUMMARY")
        st.success(res["summary"])
        # st.subheader("🏥 FHIR RECORD")
        # st.json(res["fhir"])
        with st.expander("🏥 View FHIR Record (Click to expand)"):
            st.write("FHIR Status:", res["fhir_status"])
            st.json(res["fhir"])

        # Trace
        # st.subheader("🔍 TRACE")
        # st.write("Trace ID:", res["trace_id"])
        # st.write("Agents:", res["agents_used"])
        # st.write("Latency:", res["latency"])
        # with st.expander("🔍 Trace Info (Click to expand)"):
        #     st.write("Trace ID:", res["trace_id"])
        #     st.write("Agents:", res["agents_used"])
        #     st.write("Latency:", res["latency"])

        with st.expander("🔍 Trace Info (MLflow-style)"):
    
            trace = res["trace"]

            st.write("Trace ID:", trace["trace_id"])
            st.write("Status:", trace["status"])
            st.write("Total Latency:", trace["latency"], "seconds")

            st.markdown("**Agents Executed:**")
            st.write(trace["agents"])

            st.markdown("**Step-wise Timings:**")
            st.json(trace["step_timings"])

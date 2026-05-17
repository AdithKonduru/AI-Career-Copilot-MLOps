import streamlit as st
import requests
import plotly.graph_objects as go
import time
# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="AI Career Copilot",
    layout="wide"
)
# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
st.sidebar.title("🚀 AI Career Copilot")
st.sidebar.info("""
Built using:

- FastAPI
- Ollama
- ChromaDB
- MLflow
- Streamlit
- Plotly
- Sentence Transformers
""")
st.sidebar.success("GenAI + MLOps Portfolio Project")
# ---------------------------------------------------
# MAIN TITLE
# ---------------------------------------------------
st.title("🚀 AI Career Copilot")
st.write("Upload Resume + Job Description")
# ---------------------------------------------------
# FILE UPLOAD
# ---------------------------------------------------
resume = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)
# ---------------------------------------------------
# JOB DESCRIPTION
# ---------------------------------------------------
job_description = st.text_area(
    "Paste Job Description",
    height=300
)
# ---------------------------------------------------
# ANALYZE BUTTON
# ---------------------------------------------------
if st.button("Analyze Resume"):
    if resume and job_description:
        files = {
            "resume": resume
        }
        data = {
            "job_description": job_description
        }
        # -------------------------------------------
        # START TIMER
        # -------------------------------------------
        start = time.time()
        # -------------------------------------------
        # API REQUEST
        # -------------------------------------------
        with st.spinner("Analyzing Resume..."):
            response = requests.post(
                "http://127.0.0.1:8001/analyze",
                files=files,
                data=data
            )
        # -------------------------------------------
        # END TIMER
        # -------------------------------------------
        end = time.time()
        # -------------------------------------------
        # SUCCESS RESPONSE
        # -------------------------------------------
        if response.status_code == 200:
            st.success("✅ Resume Analysis Completed Successfully!")
            result = response.json()
            if "error" in result:
                st.error(result["error"])
            else:
                analysis = result["analysis"]
                ats_score = analysis["ATS_Score"]
                ai_response = analysis["AI_Response"]
                # METRICS
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(
                        "ATS Score",
                        f"{ats_score}%"
                    )
                with col2:
                    st.metric(
                        "Response Time",
                        f"{round(end - start, 2)} sec"
                    )
                # TABS                
                tab1, tab2 = st.tabs([
                    "📊 ATS Score",
                    "🤖 AI Analysis"
                ])
                # ATS TAB
                with tab1:
                    st.subheader("ATS Score")
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number",
                        value=ats_score,
                        domain={'x': [0, 1], 'y': [0, 1]},
                        title={'text': "ATS Score"},
                        gauge={
                            'axis': {'range': [0, 100]},
                            'steps': [
                                {
                                    'range': [0, 50],
                                    'color': "red"
                                },
                                {
                                    'range': [50, 75],
                                    'color': "yellow"
                                },
                                {
                                    'range': [75, 100],
                                    'color': "green"
                                }
                            ]
                        }
                    ))
                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )
                # AI ANALYSIS TAB
                with tab2:
                    st.subheader("AI Analysis")
                    st.write(ai_response)
                    # DOWNLOAD BUTTON
                    st.download_button(
                        label="📥 Download Analysis Report",
                        data=ai_response,
                        file_name="ai_resume_analysis.txt",
                        mime="text/plain"
                    )
        # BACKEND ERROR
        else:
            st.error("❌ Backend Error")
    # EMPTY INPUT WARNING
    else:
        st.warning(
            "⚠ Please upload resume and enter job description"
        )
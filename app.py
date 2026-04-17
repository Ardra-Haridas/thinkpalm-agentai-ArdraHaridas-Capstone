"""
AgentOps Monitor Dashboard
==========================
Author: Ardra Haridas (Backend Dev)
Description: A stateful multi-agent pipeline for automated code auditing.
Powered by: LangGraph, Groq (Llama 3), and Streamlit.
"""

import streamlit as st
import os
from src.graph.graph import create_graph
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AgentOps Monitor", layout="wide")

st.title("🛡️ AgentOps Monitor")
st.markdown("Automated AI Code Review & Documentation Pipeline")

# Sidebar for Configuration
with st.sidebar:
    st.header("Configuration")
    found_key = os.getenv("GROQ_API_KEY", "")
    api_key = st.text_input("Groq API Key", value=found_key, type="password")
    
    if api_key:
        os.environ["GROQ_API_KEY"] = api_key
        st.success("✅ Groq Key Loaded")
    else:
        st.warning("⚠️ No Groq Key found")
    
    st.divider()
    st.info("This system uses 3 specialized agents: Reviewer, Doc Writer, and Manager.")

# File Selection
st.header("Select Source Code to Audit")
uploaded_file = st.file_uploader("Upload a Python file", type=["py"])

sample_file_path = "sample_app.py"
use_sample = st.checkbox("Use Sample FastAPI App (sample_app.py)")

code_to_audit = ""
file_name = ""

if uploaded_file is not None:
    code_to_audit = uploaded_file.getvalue().decode("utf-8")
    file_name = uploaded_file.name
elif use_sample:
    if os.path.exists(sample_file_path):
        with open(sample_file_path, "r") as f:
            code_to_audit = f.read()
            file_name = "sample_app.py"
    else:
        st.error("sample_app.py not found.")

if code_to_audit:
    with st.expander("Show Source Code"):
        st.code(code_to_audit, language="python")

    if st.button("🚀 Run Agentic Audit"):
        if not os.getenv("GROQ_API_KEY"):
            st.error("Please provide a Groq API Key in the sidebar.")
        else:
            with st.status("Agents are working...", expanded=True) as status:
                st.write("Initializing LangGraph...")
                graph = create_graph(api_key=api_key)
                
                initial_state = {
                    "code_content": code_to_audit,
                    "file_name": file_name,
                    "messages": [],
                    "iteration": 0
                }
                
                # Using a thread ID for persistent memory
                config = {"configurable": {"thread_id": "audit_1"}}
                
                st.write("Agents engaged. Running workflow...")
                result = graph.invoke(initial_state, config=config)
                
                status.update(label="Audit Complete!", state="complete")

            # Display Results
            tab1, tab2, tab3 = st.tabs(["📊 Review Findings", "📝 Generated Documentation", "📁 Final Report"])
            
            with tab1:
                st.markdown(result.get("review_findings", "No findings."))
            
            with tab2:
                st.markdown(result.get("documentation", "No documentation generated."))
                
    with tab3:
        st.markdown(result.get("final_report", "No final report."))

    # ADDED: Detailed Agent Communications (for extra credit!)
    st.divider()
    with st.expander("🛠️ View Detailed Agent Orchestration Logs"):
        st.write("Below is the chronological sequence of internal agent interactions:")
        for msg in result.get("messages", []):
            st.chat_message(msg.type).write(msg.content)

else:
    st.info("Please upload a file or select the sample app to begin.")

# Capstone Sandbox — Full Agent Pipeline
### Automated Agentic Code Auditor

**Author**: Ardra Haridas  
**Track**: Backend Development  
**Lab Name**: Capstone Sandbox — Full Agent Pipeline

---

## 📖 Project Overview
The **AgentOps Monitor** is an end-to-end agentic pipeline designed to automate the process of code auditing and documentation. Built with **LangGraph** and powered by **Groq (Llama 3)**, it orchestrates three specialized agents to review source code, generate technical documentation, and manage the final report delivery.

### The Team:
1.  **Reviewer Agent**: Analyzes Python code for security vulnerabilities, bugs, and performance improvements.
2.  **Doc Writer Agent**: Generates comprehensive technical documentation for the functions and logic.
3.  **Manager Agent**: Consolidates the findings into a final report and delivers it through the UI.

---

## 🛠️ Tech Stack & Tools
- **LLM Engine**: Groq (Llama 3.3 70B Versatile)
- **Orchestration**: LangGraph (Stateful Multi-Agent Workflows)
- **Frontend**: Streamlit
- **Persistence**: LangGraph Memory (MemorySaver)
- **Environment**: Python 3.11+, dotenv

---

## 🚀 How to Run

1.  **Clone the repository** and navigate to the project folder:
    ```bash
    cd agentops_monitor
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure API Key**:
    - Create a `.env` file or use the sidebar in the app.
    - Set `GROQ_API_KEY=your_key_here`

4.  **Launch the Dashboard**:
    ```bash
    streamlit run app.py
    ```

5.  **Audit Code**: Paste Python code into the text area or select a file and click **"Run Agentic Audit"**.

---

## 📝 Observations
- **Performance**: Switching to Groq reduced agent response times from ~15 seconds to under 2 seconds per agent.
- **Accuracy**: Llama 3 consistently identified security patterns that simpler models missed.
- **Memory**: Using LangGraph's `MemorySaver` allowed the Manager agent to contextually refer back to the Reviewer's findings without re-running the entire analysis.

---

## 📸 Screenshots
*(Saved in the [/screenshots](./screenshots) folder)*
1. `dashboard_main.png` - Showing the UI and successful audit completion.
2. `agent_logs.png` - Showing the multi-agent orchestration logs.

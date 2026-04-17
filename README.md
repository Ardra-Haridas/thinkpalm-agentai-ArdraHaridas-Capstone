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

## 📐 System Architecture (Technical Schematic)
Our system uses a specialized **Orchestration Engine** built with LangGraph, utilizing explicit agent handoffs and a persistent memory layer.

![System Architecture](./screenshots/system_architecture.png)

> [!NOTE]  
> For a full deep-dive into the agent logic and state management, see our dedicated [ARCHITECTURE.md](./source/ARCHITECTURE.md).

---

## 🧠 Memory Layer & Persistence
To address common feedback regarding memory clarity:
- **How it works**: The system uses a `MemorySaver` checkpointer. 
- **Persistence**: Every audit is assigned a unique `thread_id`. 
- **Benefit**: This allows the **Manager Agent** to contextually retrieve and summarize the **Reviewer's** security findings without needing to re-process the code, ensuring high accuracy and low latency.

---

## 💻 CLI Walkthrough
In addition to the Web UI, you can interact with the agents via the terminal for rapid debugging:

```bash
# Set your API Key for the session
$env:GROQ_API_KEY="gsk_..."

# Run a dedicated agent check (Example)
python -c "from src.agents.reviewer import ReviewerAgent; agent = ReviewerAgent(api_key='your_key'); print(agent.invoke({'code_content': 'print(\"hello\")'}))"
```

---

## 🧠 Shared State & Persistence
This project utilizes **LangGraph's Shared State** and **MemorySaver** to manage the "brain" of the audit:
- **Shared State**: A central `TypedDict` that holds the `code_content`, `review_findings`, and `documentation`. This allows each agent to see what the previous one has done.
- **Persistence**: Using `MemorySaver`, the agentic state is persisted across threads. This means the **Manager Agent** can perfectly summarize the **Reviewer's** findings because it "remembers" the data written to the shared state in the previous node.

---

## 🔍 Sample Audit Flow
### Input (Python Code):
```python
def calc(a, b):
    return a/b
```

### Output (Agent Findings):
- **Reviewer**: "⚠️ Critical: Divide by zero vulnerability detected. Suggested fix: Add `if b == 0` check."
- **Doc Writer**: "### Function: calc\nPerforms division of two numbers. Note: Lacks error handling."
- **Manager**: "Audit Complete. 1 critical issue found, documentation generated."

---

## 🛠️ Tech Stack & Tools
- **LLM Engine**: Groq (Llama 3.3 70B Versatile)
- **Orchestration**: LangGraph (Stateful Multi-Agent Workflows)
- **Frontend**: Streamlit
- **Persistence**: LangGraph Memory (Checkpointer)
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

# Agentic Pipeline Architecture 🏗️

This document describes the internal engineering and logic of the **AgentOps Monitor**, specifically addressing the data flow and memory layer.

---

## 📐 System Technical Schematic
The following schematic outlines the interaction between the UI, the Orchestration Engine, and the Memory Store.

![System Architecture](../screenshots/system_architecture.png)

---

## 🤖 The Agents
Our system utilizes a **Directed Acyclic Graph (DAG)** of agents, built using **LangGraph**.

### 1. Reviewer Agent
- **LLM**: Llama-3.3-70b (Groq)
- **Role**: Code Analysis
- **Goal**: Scans the input code for security flaws (OWASP), logical bugs, and PEP8 compliance.
- **Output**: Writes `review_findings` to the shared state.

### 2. Doc Writer Agent
- **LLM**: Llama-3.3-70b (Groq)
- **Role**: Technical Documentation
- **Goal**: Reads the source code and the Reviewer's findings to generate detailed Markdown documentation.
- **Output**: Writes `documentation` to the shared state.

### 3. Manager Agent
- **LLM**: Llama-3.3-70b (Groq)
- **Role**: Orchestrator & Finalizer
- **Goal**: Consolidates the code, review findings, and documentation into a single, cohesive audit report.
- **Output**: Generates the `final_report`.

---

## 🧠 Shared State & Memory
The core of the system is a **Shared Agent State** (`AgentState`):
- **Graph State**: A typed dictionary that captures every agent's contribution in real-time.
- **Persistence**: Using `MemorySaver`, the system maintains a "Thread ID" for every audit session. This allows for historical context and ensures that data is never lost between agent handoffs.

---

## 🔄 Interaction Flow
1. **Trigger**: User uploads code via Streamlit.
2. **Review**: Graph invokes `ReviewerAgent`.
3. **Draft**: Graph invokes `DocWriterAgent`.
4. **Finalize**: Graph invokes `ManagerAgent`.
5. **Display**: Final state is rendered in the app tabs.

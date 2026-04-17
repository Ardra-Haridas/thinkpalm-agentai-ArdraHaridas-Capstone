from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.graph.state import AgentState
import os
from dotenv import load_dotenv

load_dotenv()

class ReviewerAgent:
    def __init__(self, api_key: str, model="llama-3.3-70b-versatile"):
        self.llm = ChatGroq(model=model, api_key=api_key)

    def invoke(self, state: AgentState):
        print("--- REVIEWER AGENT ---")
        code = state["code_content"]
        file_name = state["file_name"]
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a Senior Backend Engineer. Perform a code review for the following Python code. "
                       "Focus on bugs, performance issues, and best practices. "
                       "Provide your findings in a clear, bulleted format."),
            ("user", "File: {file_name}\n\n```{code_content}```")
        ])
        
        chain = prompt | self.llm
        result = chain.invoke({"file_name": file_name, "code_content": code})
        
        return {
            "review_findings": result.content,
            "iteration": state.get("iteration", 0) + 1
        }

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.graph.state import AgentState
import os
from dotenv import load_dotenv

load_dotenv()

class ManagerAgent:
    def __init__(self, api_key: str, model="llama-3.3-70b-versatile"):
        self.llm = ChatGroq(model=model, api_key=api_key)

    def invoke(self, state: AgentState):
        print("--- MANAGER AGENT ---")
        file_name = state["file_name"]
        review = state["review_findings"]
        doc = state["documentation"]
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are the Project Manager. provide a final overall summary of the AgentOps Audit. "
                       "Confirm that the review and documentation are complete. "
                       "Highlight any critical action items for the developer."),
            ("user", "File: {file_name}\n\nReview Findings:\n{review_findings}\n\nDocumentation:\n{documentation}")
        ])
        
        chain = prompt | self.llm
        result = chain.invoke({
            "file_name": file_name,
            "review_findings": review,
            "documentation": doc
        })
        
        return {
            "final_report": result.content
        }

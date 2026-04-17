from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.graph.state import AgentState
import os
from dotenv import load_dotenv

load_dotenv()

class DocWriterAgent:
    def __init__(self, api_key: str, model="llama-3.3-70b-versatile"):
        self.llm = ChatGroq(model=model, api_key=api_key)

    def invoke(self, state: AgentState):
        print("--- DOC WRITER AGENT ---")
        code = state["code_content"]
        file_name = state["file_name"]
        review = state["review_findings"]
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a Technical Writer. Based on the provided code and review findings, "
                       "generate a comprehensive Markdown documentation for this code. "
                       "Include an 'Overview' and an 'API Reference' (if applicable)."),
            ("user", "File: {file_name}\n\nCode:\n```{code_content}```\n\nReview Findings:\n{review_findings}")
        ])
        
        chain = prompt | self.llm
        result = chain.invoke({
            "file_name": file_name,
            "code_content": code,
            "review_findings": review
        })
        
        return {
            "documentation": result.content
        }

"""Code Generation Agent using ADK."""

from google.adk.agents import Agent
from app.agents.prompts.prompt_loader import load_prompt


code_agent = Agent(
    name="code_generation_agent",
    model="gemini-2.5-flash",
    description="Generates production-ready FastAPI project files from structured plan.",
    instruction=load_prompt("code_prompt.py"),
    tools=[],
)

"""Planner Agent using ADK."""

from google.adk.agents import Agent
from app.agents.prompts.prompt_loader import load_prompt


planner_agent = Agent(
    name="planner_agent",
    model="gemini-2.5-flash",
    description="Converts user specification into structured FastAPI project plan.",
    instruction=load_prompt("planner_prompt.py"),
    tools=[],
)

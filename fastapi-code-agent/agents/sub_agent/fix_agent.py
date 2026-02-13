"""Fix Agent using ADK."""

from google.adk.agents import Agent
from app.agents.prompts.prompt_loader import load_prompt


fix_agent = Agent(
    name="fix_agent",
    model="gemini-2.5-flash",
    description="Fixes errors in generated FastAPI project using traceback feedback.",
    instruction=load_prompt("fix_prompt.py"),
    tools=[],
)

"""Root Agent Orchestrator."""

from schemas import Plan, Project
from tools.validator import Validator
from agents.planner_agent import planner_agent
from agents.code_agent import code_agent
from agents.fix_agent import fix_agent
import json


class RootAgent:

    def __init__(self):
        self.validator = Validator()

    async def run(self, user_spec: str):

        # Step 1: Plan
        plan_response = await planner_agent.run(user_spec)
        plan = Plan.model_validate_json(plan_response)

        # Step 2: Generate Code
        project_response = await code_agent.run(plan.model_dump_json())
        project = Project.model_validate_json(project_response)

        # Step 3: Validation + Retry Loop
        for _ in range(2):
            result = await self.validator.validate(project)

            if result.status == "success":
                return project

            # Fix using Fix Agent
            fix_input = json.dumps({
                "project": project.model_dump(),
                "error": result.error
            })

            fixed_response = await fix_agent.run(fix_input)
            project = Project.model_validate_json(fixed_response)

        return {
            "status": "failure",
            "reason": "Max retries exceeded"
        }

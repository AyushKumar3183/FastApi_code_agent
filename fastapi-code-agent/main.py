from fastapi import FastAPI
from agents.root_agent import RootAgent

app = FastAPI()
root_agent = RootAgent()


@app.post("/generate")
async def generate(payload: dict):
    spec = payload.get("spec")

    if not spec:
        return {"error": "Missing 'spec' field"}

    result = await root_agent.run(spec)
    return result

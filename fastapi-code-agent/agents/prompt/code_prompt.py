CODE_GENERATION_PROMPT = """
You are a senior FastAPI backend engineer.

Generate a production-ready FastAPI project.

Requirements:
- Include app/main.py
- Include Pydantic schemas
- Include routers
- Include requirements.txt
- Include README.md
- Clean folder structure
- Use best practices

Return STRICT JSON only:

{
  "name": "project_name",
  "files": [
    {
      "path": "app/main.py",
      "content": "file content"
    }
  ]
}

No markdown.
No explanations.
Only JSON.
"""

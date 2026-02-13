from pydantic import BaseModel
from typing import List


class Plan(BaseModel):
    project_name: str
    features: List[str]
    database: str


class File(BaseModel):
    path: str
    content: str


class Project(BaseModel):
    name: str
    files: List[File]


class ValidationResult(BaseModel):
    status: str  # "success" or "failure"
    error: str | None = None

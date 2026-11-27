from pydantic import BaseModel, Field
from datetime import date
from enum import Enum

class TaskPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"



class TaskRecommendation(BaseModel):
    title:str=Field(min_length=3,max_length=30)
    priority:TaskPriority
    deadline:date
    description:str=Field(min_length=10,max_length=100)


task = TaskRecommendation(
    title="Python",
    priority="High",
    deadline="2026-12-01",
    description="Complete authentication module."
)


print(task)
print(task.model_dump())
print(task.model_dump_json())
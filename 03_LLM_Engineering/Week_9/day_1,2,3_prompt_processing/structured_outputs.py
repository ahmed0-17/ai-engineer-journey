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



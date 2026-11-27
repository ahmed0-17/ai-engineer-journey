from pydantic import BaseModel
from datetime import date


class TaskRecommendation(BaseModel):
    title:str
    priority:str
    deadline:date
    description:str
    pass
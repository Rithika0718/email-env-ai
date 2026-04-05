from pydantic import BaseModel
from typing import List

class EmailObservation(BaseModel):
    email_text: str
    sender: str
    history: List[str]

class EmailAction(BaseModel):
    category: str
    priority: str
    department: str

class Reward(BaseModel):
    score: float
# models.py
from pydantic import BaseModel
from typing import List

class ModelInfo(BaseModel):
    name: str
    description: str
    tags: List[str]

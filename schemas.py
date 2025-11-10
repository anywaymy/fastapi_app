from pydantic import BaseModel, Field
from typing import Optional


class DogBase(BaseModel):
    name: str
    breed: str


class DogCreate(DogBase):
    pass


class DogUpdate(BaseModel):
    name: Optional[str] = None
    breed: Optional[str] = None

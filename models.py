from pydantic import BaseModel

class Footballer(BaseModel):
    name: str
    country: str
    club: str
    position: str
    number: int

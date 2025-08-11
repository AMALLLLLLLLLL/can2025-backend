from pydantic import BaseModel
from datetime import datetime

class Match(BaseModel):
    id: str
    date: datetime
    home_team: str
    away_team: str
    status: str
    score: str
    stadium: str
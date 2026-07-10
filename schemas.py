from pydantic import BaseModel

class TeamCreateDTO(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    # date: int  = Filed(..., ge=2022, le=2026)
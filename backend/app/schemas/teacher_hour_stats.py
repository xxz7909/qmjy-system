"""
Pydantic schemas for teacher hour monthly stats
"""

from typing import Any, Dict, Optional

from pydantic import BaseModel, Field, conint


class TeacherHourStatsBase(BaseModel):
    campus: str
    year: conint(ge=2000, le=2100)
    month: conint(ge=1, le=12)


class TeacherHourStatsPayload(TeacherHourStatsBase):
    schedule: Dict[str, Any] = Field(default_factory=dict)
    teacher: str


class TeacherHourStatsResponse(TeacherHourStatsBase):
    schedule: Optional[Dict[str, Any]] = None
    teacher: Optional[str] = None

    class Config:
        from_attributes = True

"""
Pydantic schemas for campus staff function analysis
"""

from pydantic import BaseModel, Field
from typing import Any, Optional


class StaffFunctionAnalysisBase(BaseModel):
    校区: str = Field(..., description="校区名称")
    年份: int = Field(..., ge=2000, le=2100, description="数据年份")
    数据: Any = Field(..., description="表格数据(JSONB，含教员动态列)")


class StaffFunctionAnalysisCreate(StaffFunctionAnalysisBase):
    pass


class StaffFunctionAnalysisUpdate(BaseModel):
    年份: Optional[int] = Field(None, ge=2000, le=2100)
    数据: Optional[Any] = None


class StaffFunctionAnalysisOut(StaffFunctionAnalysisBase):
    id: int

    class Config:
        from_attributes = True

"""
企业调研汇总表模型 - 支持动态列
"""

from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from app.models.user import Base as AccountBase


class 企业调研汇总表(AccountBase):
    """
    企业调研汇总表 - 支持动态列
    columns: 列配置，格式为 [{"key": "beijing", "label": "北京"}, ...]
    rows: 行数据，格式为 [{"campus": "盛邦", "data": {"beijing": 10, "shanghai": 20, ...}}, ...]
    """
    __tablename__ = 'campus_academic_enterprise_survey_summary_v2'
    __table_args__ = {'schema': 'academic'}
    
    id = Column(Integer, primary_key=True, autoincrement=True, comment='主键ID')
    年份 = Column(Integer, nullable=False, index=True, comment='年份')
    columns = Column(JSONB, nullable=False, default=list, comment='列配置')
    rows = Column(JSONB, nullable=False, default=list, comment='行数据')
    创建时间 = Column(DateTime, server_default=func.now(), nullable=False)
    更新时间 = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            '年份': self.年份,
            'columns': self.columns,
            'rows': self.rows,
            '创建时间': self.创建时间.isoformat() if self.创建时间 else None,
            '更新时间': self.更新时间.isoformat() if self.更新时间 else None,
        }

"""
Model for campus academic questionbank writing summary (academic schema)
校区学术部题库编写汇总表 - 支持动态列
"""

from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class 校区学术部题库编写汇总表(AccountBase):
    """
    题库编写汇总表 - 支持动态列
    
    数据结构说明:
    - columns: 列配置数组 [{"key": "network", "label": "网络云运维"}, ...]
               每个专业列包含 新编 和 修改 两个子列
    - rows: 各校区数据 [{"campus": "盛邦", "data": {"network_new": 10, "network_edit": 5, ...}}, ...]
    """
    __tablename__ = "campus_academic_questionbank_writing_summary_v2"
    __table_args__ = {"schema": "academic"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    年份 = Column(Integer, nullable=False, comment="年份")
    # 列配置（动态列）: [{"key": "network", "label": "网络云运维"}, {"key": "ai", "label": "人工智能"}, ...]
    columns = Column(JSONB, nullable=False, default=list, comment="列配置（JSONB数组）")
    # 行数据: [{"campus": "盛邦", "data": {"network_new": 10, "network_edit": 5, ...}}, ...]
    rows = Column(JSONB, nullable=False, default=list, comment="各校区数据（JSONB数组）")
    创建时间 = Column(DateTime, server_default=func.now(), nullable=False)
    更新时间 = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "年份": self.年份,
            "columns": self.columns,
            "rows": self.rows,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }


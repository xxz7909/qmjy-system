"""
就业模块校区表模型
为每个校区创建独立的就业明细表
"""

from sqlalchemy import Column, Integer, String, Date, DECIMAL, DateTime, Index, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class 就业明细表_盛邦校区(Base):
    """盛邦校区就业明细表"""
    __tablename__ = "就业明细表_盛邦校区"
    
    # 主键
    明细ID = Column(Integer, primary_key=True, autoincrement=True, comment="明细ID")
    
    # 基本信息
    序号 = Column(Integer, nullable=False, comment="序号")
    姓名 = Column(String(50), nullable=False, comment="姓名")
    性别 = Column(String(10), nullable=False, comment="性别")
    年龄 = Column(Integer, nullable=False, comment="年龄")
    所报专业 = Column(String(50), nullable=False, comment="所报专业")
    学历 = Column(String(20), nullable=False, comment="学历")
    联系电话 = Column(String(20), nullable=False, comment="联系电话")
    入职时间 = Column(Date, nullable=False, comment="入职时间")
    校区 = Column(String(50), nullable=False, default="盛邦校区", comment="所属校区")
    就业地区 = Column(String(50), nullable=False, comment="就业地区")
    就业单位 = Column(String(200), nullable=False, comment="就业单位")
    就业岗位 = Column(String(100), nullable=False, comment="就业岗位")
    转正薪资 = Column(Text, nullable=True, comment="转正薪资详情")
    转正金额 = Column(DECIMAL(10, 2), nullable=True, comment="转正金额")
    回访情况 = Column(Text, nullable=True, comment="回访情况")
    回访入职公司 = Column(String(200), nullable=True, comment="回访入职公司")
    回访转正金额 = Column(DECIMAL(10, 2), nullable=True, comment="回访转正金额")
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

    __table_args__ = (
        Index('idx_姓名', '姓名'),
        Index('idx_入职时间', '入职时间'),
        Index('idx_就业地区', '就业地区'),
        Index('idx_就业单位', '就业单位'),
        Index('idx_校区', '校区'),
    )

    def __repr__(self):
        return f"<就业明细表_盛邦校区(序号={self.序号}, 姓名={self.姓名}, 就业单位={self.就业单位})>"

    def to_dict(self):
        return {
            "明细ID": self.明细ID,
            "序号": self.序号,
            "姓名": self.姓名,
            "性别": self.性别,
            "年龄": self.年龄,
            "所报专业": self.所报专业,
            "学历": self.学历,
            "联系电话": self.联系电话,
            "入职时间": self.入职时间.isoformat() if self.入职时间 else None,
            "校区": self.校区,
            "就业地区": self.就业地区,
            "就业单位": self.就业单位,
            "就业岗位": self.就业岗位,
            "转正薪资": self.转正薪资,
            "转正金额": float(self.转正金额) if self.转正金额 else None,
            "回访情况": self.回访情况,
            "回访入职公司": self.回访入职公司,
            "回访转正金额": float(self.回访转正金额) if self.回访转正金额 is not None else None,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }

# 为其他校区创建类似的模型类
def create_campus_employment_model(campus: str):
    """为指定校区创建就业明细表模型"""
    table_name = f"就业明细表_{campus.replace('校区', '')}"
    
    class CampusEmploymentModel(Base):
        __tablename__ = table_name
        
        # 主键
        明细ID = Column(Integer, primary_key=True, autoincrement=True, comment="明细ID")
        
        # 基本信息
        序号 = Column(Integer, nullable=False, comment="序号")
        姓名 = Column(String(50), nullable=False, comment="姓名")
        性别 = Column(String(10), nullable=False, comment="性别")
        年龄 = Column(Integer, nullable=False, comment="年龄")
        所报专业 = Column(String(50), nullable=False, comment="所报专业")
        学历 = Column(String(20), nullable=False, comment="学历")
        联系电话 = Column(String(20), nullable=False, comment="联系电话")
        入职时间 = Column(Date, nullable=False, comment="入职时间")
        校区 = Column(String(50), nullable=False, default=campus, comment="所属校区")
        就业地区 = Column(String(50), nullable=False, comment="就业地区")
        就业单位 = Column(String(200), nullable=False, comment="就业单位")
        就业岗位 = Column(String(100), nullable=False, comment="就业岗位")
        转正薪资 = Column(Text, nullable=True, comment="转正薪资详情")
        转正金额 = Column(DECIMAL(10, 2), nullable=True, comment="转正金额")
        回访情况 = Column(Text, nullable=True, comment="回访情况")
        回访入职公司 = Column(String(200), nullable=True, comment="回访入职公司")
        回访转正金额 = Column(DECIMAL(10, 2), nullable=True, comment="回访转正金额")
        创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
        更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")

        __table_args__ = (
            Index('idx_姓名', '姓名'),
            Index('idx_入职时间', '入职时间'),
            Index('idx_就业地区', '就业地区'),
            Index('idx_就业单位', '就业单位'),
            Index('idx_校区', '校区'),
        )

        def __repr__(self):
            return f"<{table_name}(序号={self.序号}, 姓名={self.姓名}, 就业单位={self.就业单位})>"

        def to_dict(self):
            return {
                "明细ID": self.明细ID,
                "序号": self.序号,
                "姓名": self.姓名,
                "性别": self.性别,
                "年龄": self.年龄,
                "所报专业": self.所报专业,
                "学历": self.学历,
                "联系电话": self.联系电话,
                "入职时间": self.入职时间.isoformat() if self.入职时间 else None,
                "校区": self.校区,
                "就业地区": self.就业地区,
                "就业单位": self.就业单位,
                "就业岗位": self.就业岗位,
                "转正薪资": self.转正薪资,
                "转正金额": float(self.转正金额) if self.转正金额 else None,
                "回访情况": self.回访情况,
                "回访入职公司": self.回访入职公司,
                "回访转正金额": float(self.回访转正金额) if self.回访转正金额 is not None else None,
                "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
                "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
            }
    
    return CampusEmploymentModel

# 创建所有校区的模型
CAMPUS_MODELS = {}
for campus in ["盛邦校区", "冀美校区", "校园校区", "晋美校区", "原美校区", "太美校区", "桂美校区"]:
    CAMPUS_MODELS[campus] = create_campus_employment_model(campus)

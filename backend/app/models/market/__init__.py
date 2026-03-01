"""
市场模块数据库模型
"""

from sqlalchemy import Column, Integer, String, Date, DateTime, DECIMAL, Index
from sqlalchemy.sql import func

from .base import MarketBase
from .account_sentiment import MarketAccountSentimentRegister
from .meeting_record import MarketMeetingRecord
from .employee_interview_records import MarketEmployeeInterviewRecord
from .partner_contacts import MarketPartnerContact
from .weekly_training import MarketWeeklyTraining
from .monthly_training import MarketMonthlyTraining
from .summary_training import MarketSummaryTraining
from .network_plan import MarketNetworkPlan
from .staff_function_analysis import (
    市场部功能分析员工表,
    市场部中层功能分析表,
    市场部中层功能分析权重表,
    市场部网推功能分析表,
    市场部网聊功能分析表,
    市场部AI研发功能分析表,
)
from .video_production_detail import 市场部视频制作明细表
from .shooting_detail import 市场部月拍摄明细表
from .weekly_edit_report import 市场部剪辑周度汇报表
from .monthly_edit_report import 市场部剪辑月度汇报表
from .daily_reputation_data import 市场部口碑日度数据表
from .online_partner_daily import 市场部网络合作伙伴日度数据表
from .sem_daily_data import 市场部SEM百度推广日度数据表, 市场部SEM其他平台日度数据表
from .kuaishou_daily_data import 市场部快手日度数据表
from .douyin_daily_data import 市场部抖音日度数据表
from .bilibili_daily_data import 市场部B站日度数据表
from .xiaohongshu_daily_data import 市场部小红书日度数据表
from .wechat_video_daily_data import 市场部微信视频号日度数据表
from .network_consultant_chat_rate import 网络咨询师A组聊出率表, 网络咨询师B组聊出率表
from .newmedia_platform_plan import 新媒体平台计划表
from .monthly_plan_data import (
    市场部网络合作伙伴月度计划表,
    市场部口碑月度计划表,
    市场部免费推广月度计划表,
)
from .campus_core_annual_data import 校区核心年度数据表

# 百度营销API模型
from app.services.market.baidu_marketing.models import (
    BaiduMarketingApp,
    BaiduMarketingToken,
    BaiduMarketingAuthLog,
)


class 投放明细表(MarketBase):
    """投放明细表 - 对应SQL中的投放明细表"""
    
    __tablename__ = "投放明细表"
    
    # 主键
    明细ID = Column(Integer, primary_key=True, autoincrement=True, comment="明细ID")
    
    # 基本信息
    日期 = Column(Date, nullable=False, comment="日期(年月日)")
    媒体来源 = Column(String(10), nullable=False, comment="媒体来源")
    消费金额 = Column(DECIMAL(10, 2), nullable=False, default=0.00, comment="消费金额(元)")
    
    # 投放数据
    展现量 = Column(Integer, nullable=False, default=0, comment="展现量")
    点击量 = Column(Integer, nullable=False, default=0, comment="点击量")
    IP = Column(Integer, nullable=False, default=0, comment="IP")
    PV = Column(Integer, nullable=False, default=0, comment="PV")
    
    # 转化数据
    对话量 = Column(Integer, nullable=False, default=0, comment="对话量")
    有效对话 = Column(Integer, nullable=False, default=0, comment="有效对话")
    咨询量 = Column(Integer, nullable=False, default=0, comment="咨询量")
    
    # 时间戳
    创建时间 = Column(DateTime, default=func.current_timestamp(), comment="创建时间")
    更新时间 = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间")
    
    # 索引
    __table_args__ = (
        Index('idx_日期', '日期'),
        Index('idx_媒体来源', '媒体来源'),
    )
    
    def __repr__(self):
        return f"<投放明细表(明细ID={self.明细ID}, 日期={self.日期}, 媒体来源={self.媒体来源})>"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            "明细ID": self.明细ID,
            "日期": self.日期.isoformat() if self.日期 else None,
            "媒体来源": self.媒体来源,
            "消费金额": float(self.消费金额) if self.消费金额 else 0.0,
            "展现量": self.展现量,
            "点击量": self.点击量,
            "IP": self.IP,
            "PV": self.PV,
            "对话量": self.对话量,
            "有效对话": self.有效对话,
            "咨询量": self.咨询量,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }


# =====================================# 各校区投放明细表模型
# =====================================
def create_campus_table_class(table_name, campus_name):
    """创建校区投放明细表类"""
    
    # 生成唯一的索引名前缀（使用表名）
    index_prefix = f"idx_{table_name}"

    def _repr(self):
        return f"<{table_name}(明细ID={self.明细ID}, 日期={self.日期}, 媒体来源={self.媒体来源})>"

    def _to_dict(self):
        """转换为字典格式"""
        return {
            "明细ID": self.明细ID,
            "日期": self.日期.isoformat() if self.日期 else None,
            "媒体来源": self.媒体来源,
            "消费金额": float(self.消费金额) if self.消费金额 else 0.0,
            "展现量": self.展现量,
            "点击量": self.点击量,
            "IP": self.IP,
            "PV": self.PV,
            "对话量": self.对话量,
            "有效对话": self.有效对话,
            "咨询量": self.咨询量,
            "创建时间": self.创建时间.isoformat() if self.创建时间 else None,
            "更新时间": self.更新时间.isoformat() if self.更新时间 else None,
        }

    attrs = {
        "__tablename__": table_name,
        "__doc__": f"{campus_name}投放明细表",
        "明细ID": Column(Integer, primary_key=True, autoincrement=True, comment="明细ID"),
        "日期": Column(Date, nullable=False, comment="日期(年月日)"),
        "媒体来源": Column(String(10), nullable=False, comment="媒体来源"),
        "消费金额": Column(DECIMAL(10, 2), nullable=False, default=0.00, comment="消费金额(元)"),
        "展现量": Column(Integer, nullable=False, default=0, comment="展现量"),
        "点击量": Column(Integer, nullable=False, default=0, comment="点击量"),
        "IP": Column(Integer, nullable=False, default=0, comment="IP"),
        "PV": Column(Integer, nullable=False, default=0, comment="PV"),
        "对话量": Column(Integer, nullable=False, default=0, comment="对话量"),
        "有效对话": Column(Integer, nullable=False, default=0, comment="有效对话"),
        "咨询量": Column(Integer, nullable=False, default=0, comment="咨询量"),
        "创建时间": Column(DateTime, default=func.current_timestamp(), comment="创建时间"),
        "更新时间": Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp(), comment="更新时间"),
        "__table_args__": (
            Index(f"{index_prefix}_日期", "日期"),
            Index(f"{index_prefix}_媒体来源", "媒体来源"),
        ),
        "__repr__": _repr,
        "to_dict": _to_dict,
    }

    return type(table_name, (MarketBase,), attrs)


# 创建各校区投放明细表类
盛邦投放明细表 = create_campus_table_class("盛邦投放明细表", "盛邦校区")
冀美投放明细表 = create_campus_table_class("冀美投放明细表", "冀美校区")
石美投放明细表 = create_campus_table_class("石美投放明细表", "石美校区")
晋美投放明细表 = create_campus_table_class("晋美投放明细表", "晋美校区")
原美投放明细表 = create_campus_table_class("原美投放明细表", "原美校区")
太美投放明细表 = create_campus_table_class("太美投放明细表", "太美校区")
桂美投放明细表 = create_campus_table_class("桂美投放明细表", "桂美校区")


__all__ = [
    'MarketBase',
    'MarketAccountSentimentRegister',
    'MarketMeetingRecord',
    'MarketEmployeeInterviewRecord',
    'MarketPartnerContact',
    'MarketWeeklyTraining',
    'MarketMonthlyTraining',
    'MarketSummaryTraining',
    'MarketNetworkPlan',
    '市场部功能分析员工表',
    '市场部中层功能分析表',
    '市场部中层功能分析权重表',
    '市场部网推功能分析表',
    '市场部网聊功能分析表',
    '市场部AI研发功能分析表',
    '市场部视频制作明细表',
    '市场部月拍摄明细表',
    '市场部剪辑周度汇报表',
    '市场部剪辑月度汇报表',
    '市场部口碑日度数据表',
    '市场部网络合作伙伴日度数据表',
    '市场部SEM百度推广日度数据表',
    '市场部SEM其他平台日度数据表',
    '市场部快手日度数据表',
    '市场部抖音日度数据表',
    '市场部B站日度数据表',
    '市场部小红书日度数据表',
    '市场部微信视频号日度数据表',
    '网络咨询师A组聊出率表',
    '网络咨询师B组聊出率表',
    '新媒体平台计划表',
    '投放明细表',
    '盛邦投放明细表',
    '冀美投放明细表',
    '石美投放明细表',
    '晋美投放明细表',
    '原美投放明细表',
    '太美投放明细表',
    '桂美投放明细表',
    'create_campus_table_class',
    '校区核心年度数据表',
    # 百度营销API
    'BaiduMarketingApp',
    'BaiduMarketingToken',
    'BaiduMarketingAuthLog',
]

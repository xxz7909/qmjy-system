"""
Audit log models for tracking user actions and data changes.
"""

from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.user import Base as AccountBase


class LogEntry(AccountBase):
    __tablename__ = "logs"
    __table_args__ = (
        Index("ix_logs_user_id_ts", "user_id", "ts"),
        Index("ix_logs_username_ts", "username", "ts"),
        Index("ix_logs_action_ts", "action", "ts"),
        {"schema": "public"},
    )

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    ts = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    user_id = Column(Integer, nullable=True)
    username = Column(String(50), nullable=True)
    real_name = Column(String(50), nullable=True)
    action = Column(String(200), nullable=False)
    action_display = Column(String(200), nullable=True)
    action_category = Column(String(50), nullable=True)
    module = Column(String(100), nullable=True)
    endpoint = Column(String(200), nullable=True)
    method = Column(String(10), nullable=True)
    status_code = Column(Integer, nullable=True)
    latency_ms = Column(Integer, nullable=True)
    ip = Column(String(45), nullable=True)
    user_agent = Column(String(300), nullable=True)
    request_id = Column(String(64), nullable=True)
    success = Column(Boolean, nullable=False, default=True)
    error_message = Column(Text, nullable=True)
    resource_summary = Column(JSONB, nullable=True)
    extra = Column(JSONB, nullable=True)

    resources = relationship(
        "LogResource",
        back_populates="log",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "ts": self.ts.isoformat() if self.ts else None,
            "user_id": self.user_id,
            "username": self.username,
            "real_name": self.real_name,
            "action": self.action,
            "action_display": self.action_display,
            "action_category": self.action_category,
            "module": self.module,
            "endpoint": self.endpoint,
            "method": self.method,
            "status_code": self.status_code,
            "latency_ms": self.latency_ms,
            "ip": self.ip,
            "user_agent": self.user_agent,
            "request_id": self.request_id,
            "success": self.success,
            "error_message": self.error_message,
            "resource_summary": self.resource_summary,
            "extra": self.extra,
        }


class LogResource(AccountBase):
    __tablename__ = "log_resources"
    __table_args__ = (
        Index("ix_log_resources_log_id", "log_id"),
        Index("ix_log_resources_table_record", "schema_name", "table_name", "record_id"),
        {"schema": "public"},
    )

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    log_id = Column(
        BigInteger,
        ForeignKey("public.logs.id", ondelete="CASCADE"),
        nullable=False,
    )
    schema_name = Column(String(50), nullable=False)
    table_name = Column(String(100), nullable=False)
    record_id = Column(String(128), nullable=True)
    record_pk = Column(JSONB, nullable=True)
    biz_key = Column(String(200), nullable=True)
    op = Column(String(16), nullable=False)
    before = Column(JSONB, nullable=True)
    after = Column(JSONB, nullable=True)
    diff = Column(JSONB, nullable=True)
    sensitivity_level = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    log = relationship("LogEntry", back_populates="resources")

    def to_dict(self):
        return {
            "id": self.id,
            "log_id": self.log_id,
            "schema_name": self.schema_name,
            "table_name": self.table_name,
            "record_id": self.record_id,
            "record_pk": self.record_pk,
            "biz_key": self.biz_key,
            "op": self.op,
            "before": self.before,
            "after": self.after,
            "diff": self.diff,
            "sensitivity_level": self.sensitivity_level,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

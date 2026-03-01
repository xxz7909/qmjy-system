from __future__ import annotations

from typing import List

from sqlalchemy.orm import Session

from app.crud.market.meeting_record import list_rows as crud_list_rows, replace_all
from app.schemas.market.meeting_record import MeetingRecordRowCreate


def list_rows(db: Session):
    return crud_list_rows(db)


def bulk_save(db: Session, rows: List[MeetingRecordRowCreate]):
    return replace_all(db, rows)


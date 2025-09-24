import uuid
from typing import Any

from sqlmodel import Session, select

from app.core.security import get_password_hash, verify_password
from app.models import Param, ParamCreate


def create_param(*, session: Session, param_in: ParamCreate, owner_id: uuid.UUID) -> Param:
    db_param = Param.model_validate(param_in, update={"owner_id": owner_id})
    session.add(db_param)
    session.commit()
    session.refresh(db_param)
    return db_param

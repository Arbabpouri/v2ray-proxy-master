from datetime import datetime
from typing import Optional
from app.schemas.base import DomainBase
from app.infrastructure.db.models.enum import VpnTypeEnum, OperatorsEnum


class VpnModelDomain(DomainBase):
    vpn_type: VpnTypeEnum
    operator: OperatorsEnum
    chat_id: int
    message_id: int
    created_at: Optional[datetime] = None


class VpnRatingModelDomain(DomainBase):
    vpn_id: int
    user_id: int
    is_connected: bool

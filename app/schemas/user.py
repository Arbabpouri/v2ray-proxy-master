from datetime import datetime
from typing import Optional
from app.schemas.base import DomainBase
from app.infrastructure.db.models.enum import OperatorsEnum


class UserModelDomain(DomainBase):
    telegram_user_id: int
    balance: int
    is_admin: bool
    is_banned: bool
    language: str
    operator: Optional[OperatorsEnum] = None
    referral_code: Optional[str] = None
    referral_reward_given: Optional[bool] = None
    referred_by_telegram_user_id: Optional[int] = None
    created_datetime: Optional[datetime] = None
    last_datetime_membership_check: Optional[datetime] = None


class UserCacheDomain(DomainBase):
    state: int
    target: int | str | None = None
    operator_name: Optional[str] = None
    vpn_type_name: Optional[str] = None

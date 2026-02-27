from enum import Enum
from datetime import datetime, timezone
from sqlalchemy import Enum as EnumType
from sqlalchemy import DateTime, BigInteger, ForeignKey, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.infrastructure.db.sql import BaseModelSql
from app.infrastructure.db.models.enum import VpnTypeEnum, OperatorsEnum


class VpnSqlModel(BaseModelSql):
    __tablename__ = "vpns"

    vpn_type: Mapped[VpnTypeEnum] = mapped_column(
        EnumType(VpnTypeEnum, name="vpn_type_enum"),
        nullable=False,
        index=True,
    )
    
    oprator: Mapped[OperatorsEnum] = mapped_column(
        EnumType(OperatorsEnum),
        nullable=False,
        index=True
    )

    chat_id: Mapped[int] = mapped_column(
        BigInteger(),
        nullable=False,
    )

    message_id: Mapped[int] = mapped_column(
        BigInteger(),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(tz=timezone.utc),
        server_default=func.now(),
    )

    ratings: Mapped[list["VpnRatingSqlModel"]] = relationship(
        "VpnRatingSqlModel",
        back_populates="vpn",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        UniqueConstraint(
            "chat_id",
            "message_id",
            name="uq_vpn_chat_message",
        ),
    )


class VpnRatingSqlModel(BaseModelSql):
    __tablename__ = "vpn_ratings"

    vpn_id: Mapped[int] = mapped_column(
        ForeignKey("vpns.id"),
        nullable=False,
        index=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.telegram_user_id"),
        nullable=False,
        index=True,
    )

    is_connected : Mapped[bool] = mapped_column(
        nullable=False,
    )

    vpn: Mapped["VpnSqlModel"] = relationship(
        "VpnSqlModel",
        back_populates="ratings",
    )

    user: Mapped["UserSqlModel"] = relationship(
        "UserSqlModel",
        back_populates="vpn_ratings",
    )

    __table_args__ = (
        UniqueConstraint(
            "vpn_id",
            "user_id",
            name="uq_vpn_user_rating",
        ),
    )


from app.infrastructure.db.models.sql.user import UserSqlModel

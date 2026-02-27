import random
import abc
from sqlalchemy import select
from sqlalchemy.sql import func
from app.repositories.db.base import SqlRepoBase, MongoRepoBase
from app.schemas.vpn import VpnModelDomain
from app.infrastructure.db.models.sql.vpn import VpnSqlModel
from app.infrastructure.db.models.enum import VpnTypeEnum, OperatorsEnum


class VpnRepoBase(abc.ABC):
    
    domain: VpnModelDomain = VpnModelDomain
    
    @abc.abstractmethod
    async def get_random_vpn(self, vpn_type: VpnTypeEnum, operator: OperatorsEnum) -> VpnModelDomain | None:
        pass
    
    @abc.abstractmethod
    async def get_vpn_by_chat_message_ids(self, chat_id: int, message_id: int) -> VpnModelDomain | None:
        pass
    

class VpnSqlRepo(SqlRepoBase[VpnModelDomain, VpnSqlModel], VpnRepoBase):
    
    model = VpnSqlModel
    
    def __init__(self):
        super().__init__()
    
    async def get_random_vpn(self, vpn_type: VpnTypeEnum, operator: OperatorsEnum) -> VpnModelDomain | None:
        async with self._get_conn() as session:
            count_stmt = (
                select(func.count()).
                select_from(self.model).
                where(self.model.vpn_type == vpn_type).
                where(self.model.operator == operator)
            )
            total = await session.scalar(count_stmt)
            
            if not total:
                return None

            offset: int = random.randint(0, total - 1)
            
            stmt = (
                select(self.model).
                where(self.model.vpn_type == vpn_type).
                where(self.model.operator == operator).
                offset(offset).
                limit(1)
            )
            
            result = await session.execute(statement=stmt)
            item = result.scalar_one_or_none()
            
            return self.domain.model_validate(item) if item else None

    async def get_vpn_by_chat_message_ids(self, chat_id: int, message_id: int) -> VpnModelDomain | None:
        async with self._get_conn() as session:
            stmt = (
                select(self.model).
                where(self.model.chat_id == chat_id).
                where(self.model.message_id == message_id)
            )
            
            result = await session.execute(statement=stmt)
            vpn = result.scalar_one_or_none()
            return self.domain.model_validate(vpn) if vpn else None

from typing import Optional
from app.services.base import DbServiceBase
from app.infrastructure.db.models.enum import VpnTypeEnum, OperatorsEnum
from app.schemas.vpn import VpnModelDomain
from app.repositories.db.vpn_repo import VpnSqlRepo


class _VpnService(DbServiceBase):
    
    def __init__(self, db_repo: VpnSqlRepo = VpnSqlRepo()):
        super().__init__(db_repo)
        self._db_repo: VpnSqlRepo
    
    async def get_random_vpn(self, vpn_type: VpnTypeEnum, operator: OperatorsEnum) -> VpnModelDomain | None:
        return await self._db_repo.get_random_vpn(
            vpn_type=vpn_type,
            operator=operator
        )
    
    async def get_vpn_by_chat_message_ids(self, chat_id: int, message_id: int) -> VpnModelDomain | None:
        return await self._db_repo.get_vpn_by_chat_message_ids(
            chat_id=int(chat_id),
            message_id=int(message_id)
        )
    
    async def get_vpn(self, id: int | str) -> VpnModelDomain | None:
        return await self._db_repo.get_by_id(id=id)
    
    async def add_vpn(
        self, 
        vpn_type: VpnTypeEnum, 
        operator: OperatorsEnum,
        chat_id: int,
        message_id: int,
    ) -> VpnModelDomain | None:
        
        vpn_exist = await self.get_vpn_by_chat_message_ids(
            chat_id=int(chat_id),
            message_id=int(message_id)
        )
        
        if not vpn_exist:
            vpn_domain = VpnModelDomain(
                vpn_type=vpn_type,
                operator=operator,
                chat_id=int(chat_id),
                message_id=int(message_id)
            )
            vpn_exist = await self._db_repo.create(
                obj=vpn_domain
            )
        
        return vpn_exist
    
    async def update_vpn(
        self,
        chat_id: int,
        message_id: int,
        vpn_type: Optional[VpnTypeEnum] = None, 
        operator: Optional[OperatorsEnum] = None,
        to_chat_id: Optional[int] = None,
        to_message_id: Optional[int] = None,
    ) -> VpnModelDomain | None:
        
        vpn_exist = await self._db_repo.get_vpn_by_chat_message_ids(
            chat_id=int(chat_id),
            message_id=int(message_id),
        )
        
        if not vpn_exist:
            return None
        
        vpn_domain = VpnModelDomain(
            id=vpn_exist.id,
            vpn_type=vpn_exist.vpn_type if vpn_type is None else vpn_type,
            operator=vpn_exist.operator if operator is None else operator ,
            chat_id=vpn_exist.chat_id if to_chat_id is None else int(to_chat_id),
            message_id=vpn_exist.message_id if to_message_id is None else int(to_message_id),
        )
        
        return await self._db_repo.update(obj=vpn_domain)
    
    async def delete_vpn(self,  chat_id: int, message_id: int) -> bool:
        vpn_exist = await self.get_vpn_by_chat_message_ids(
            chat_id=int(chat_id),
            message_id=int(message_id),
        )
        
        if not vpn_exist:
            return False
        
        return await self._db_repo.delete(vpn_exist)

vpn_service= _VpnService()

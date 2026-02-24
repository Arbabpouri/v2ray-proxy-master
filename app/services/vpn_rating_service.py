from typing import Optional
from app.services.base import DbServiceBase
from app.services.user_service import user_service
from app.repositories.db.vpn_rating_repo import VpnRatingSqlRepo
from app.schemas.vpn import VpnRatingModelDomain


class _VpnRatingService(DbServiceBase):
    
    def __init__(self, db_repo: VpnRatingSqlRepo = VpnRatingSqlRepo()):
        super().__init__(db_repo)
        self._db_repo: VpnRatingSqlRepo
    
    async def get_by_id(self, id: int) -> VpnRatingModelDomain | None:
        return await self._db_repo.get_by_id(id=int(id))
    
    async def get_by_vpn_user_ids(self, vpn_id: int, user_id: int) -> VpnRatingModelDomain | None:
        return await self._db_repo.get_by_vpn_user_ids(
            vpn_id=int(vpn_id),
            user_id=int(user_id),
        )
    
    async def add_vpn_rating(
        self,
        vpn_id: int,
        user_id: int,
        is_connected : bool
    ) -> VpnRatingModelDomain | None:
        
        vpn_rating_exist = await self.get_by_vpn_user_ids(
            vpn_id=vpn_id,
            user_id=user_id,
            
        )
        
        if not vpn_rating_exist:
            user_exist = await user_service.get_user(
                telegram_user_id=int(user_id)
            )
            if user_exist:
                vpn_rating_domain = VpnRatingModelDomain(
                    vpn_id=int(vpn_id),
                    user_id=int(user_id),
                    is_connected=is_connected 
                )
                
                vpn_rating_exist = await self._db_repo.create(obj=vpn_rating_domain)

        return vpn_rating_exist
    
    async def update_vpn_rating(
        self,
        vpn_id: int,
        user_id: int,
        is_connected : Optional[bool]
    ) -> VpnRatingModelDomain | None:
        vpn_rating_exist = await self.get_by_vpn_user_ids(
            vpn_id=vpn_id,
            user_id=user_id
        )
        
        if not vpn_rating_exist:
            return None
        
        if is_connected is not None:
            vpn_rating_domain = VpnRatingModelDomain(
                id=vpn_rating_exist.id,
                vpn_id=vpn_id,
                user_id=user_id,
                is_connected=is_connected
            )
            return await self._db_repo.update(obj=vpn_rating_domain)
        
        return vpn_rating_exist
    
    async def delete_vpn_rating(self, vpn_id: int, user_id: int) -> bool:
        vpn_rating_exist = await self.get_by_vpn_user_ids(
            vpn_id=vpn_id,
            user_id=user_id
        )
        
        if not vpn_rating_exist:
            return False
        
        return await self._db_repo.delete(obj=vpn_rating_exist)

    async def get_records_count(
        self,
        vpn_id: Optional[int] = None,
        user_id: Optional[int] = None,
        is_connected: Optional[bool] = None
    ) -> int:
        fields = {}
        
        if vpn_id:
            fields["vpn_id"] = int(vpn_id)
        if user_id:
            fields["user_id"] = int(user_id)
        if is_connected:
            fields["is_connected"] = bool(is_connected)
        return await self._db_repo.get_records_count(**fields)


vpn_rating_service = _VpnRatingService()

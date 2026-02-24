import abc
from sqlalchemy import select
from app.repositories.db.base import SqlRepoBase, MongoRepoBase
from app.schemas.vpn import VpnRatingModelDomain
from app.infrastructure.db.models.sql.vpn import VpnRatingSqlModel


class VpnRatingRepoBase(abc.ABC):
    
    domain: VpnRatingModelDomain = VpnRatingModelDomain
    
    
    @abc.abstractmethod
    async def get_by_vpn_user_ids(self, vpn_id: int, user_id: int) -> VpnRatingModelDomain | None:
        pass
    

class VpnRatingSqlRepo(SqlRepoBase[VpnRatingModelDomain, VpnRatingSqlModel], VpnRatingRepoBase):
    
    model = VpnRatingSqlModel
    
    def __init__(self):
        super().__init__()
    
    
    async def get_by_vpn_user_ids(self, vpn_id: int, user_id: int) -> VpnRatingModelDomain | None:
        async with self._get_conn() as session:
            stmt = (
                select(self.model).
                where(self.model.vpn_id == vpn_id).
                where(self.model.user_id == user_id)
            )
            result = await session.execute(statement=stmt)
            vpn_rating = result.scalar_one_or_none()
            
            return self.domain.model_validate(vpn_rating) if vpn_rating else None

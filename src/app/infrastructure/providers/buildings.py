from uuid import UUID

from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from geoalchemy2.functions import ST_DWithin, ST_MakePoint, ST_SetSRID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from ..db.models import Building


class BuildingProvider:
    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        self.session = session

    async def get(self, id: UUID) -> Building:
        stmt = select(Building).where(Building.id == id, Building.is_active)
        response = await self.session.execute(stmt)
        return response.unique().scalar_one()

    async def list(
        self,
    ) -> Page[Building]:
        stmt = select(Building).where(Building.is_active).order_by(Building.id)
        return await paginate(self.session, stmt)

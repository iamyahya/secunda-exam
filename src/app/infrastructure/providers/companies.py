from uuid import UUID

from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from geoalchemy2.functions import ST_DWithin, ST_MakePoint, ST_SetSRID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from ...schemas.filters_ import Location
from ..db.models import Building, Category, Company


class CompanyProvider:
    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        self.session = session

    async def get(self, id: UUID) -> Company:
        stmt = (
            select(Company)
            .options(
                joinedload(Company.categories),
                joinedload(Company.building),
            )
            .where(Company.id == id, Company.is_active)
        )
        response = await self.session.execute(stmt)
        return response.unique().scalar_one()

    async def find_child_ids(self, paren_id: UUID, deep: int, result: list[UUID] = []):
        if deep > 0:
            result.append(paren_id)
            stmt = select(Category.id).where(
                Category.parent_id == paren_id,
                Category.is_active,
            )
            for category_id in (await self.session.execute(stmt)).scalars():
                await self.find_child_ids(category_id, deep - 1, result)
        return result

    async def list(
        self,
        deep: int | None = None,
        building: Building | None = None,
        category: Category | None = None,
        location: Location | None = None,
    ) -> Page[Company]:
        stmt = (
            select(Company)
            .join(Company.categories)
            .join(Company.building)
            .where(Company.is_active)
            .order_by(Company.id)
        )
        if building:
            stmt = stmt.where(
                Company.building_id == building.id,
            )
        elif category and deep:
            stmt = stmt.where(
                Category.id.in_(await self.find_child_ids(category.id, deep=deep)),
            )
        elif location:
            stmt = stmt.where(
                ST_DWithin(
                    Building.coords,
                    ST_SetSRID(ST_MakePoint(location.lng, location.lat), 4326),
                    location.distance,
                )
            )
        return await paginate(self.session, stmt)

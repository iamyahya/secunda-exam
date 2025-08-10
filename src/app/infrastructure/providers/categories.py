from uuid import UUID

from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..db.models import Category


class CategoryProvider:
    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        self.session = session

    async def get(self, id: UUID) -> Category:
        stmt = select(Category).where(Category.id == id, Category.is_active)
        response = await self.session.execute(stmt)
        return response.unique().scalar_one()

    async def list(
        self,
    ) -> Page[Category]:
        stmt = select(Category).where(Category.is_active).order_by(Category.id)
        return await paginate(self.session, stmt)

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi_pagination import Page
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from ..dependencies import check_api_key
from ..infrastructure import providers
from ..infrastructure.db.connection import get_session
from ..schemas import categories as sch
from ..schemas.companies import View as Company

router = APIRouter(
    prefix="/category",
    dependencies=[Depends(check_api_key)],
    tags=["Category"],
)


@router.get("", response_model=Page[sch.View])
async def list_categories(
    session: AsyncSession = Depends(get_session),
):
    return await providers.Category(session).list()


@router.get("/{category_id}/companies", response_model=Page[Company])
async def list_category_companies(
    category_id: UUID,
    deep: int = 3,
    session: AsyncSession = Depends(get_session),
):
    try:
        category = await providers.Category(session).get(category_id)
    except NoResultFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return await providers.Company(session).list(category=category, deep=deep)

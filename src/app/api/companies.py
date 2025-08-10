from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi_pagination import Page
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from ..dependencies import check_api_key
from ..infrastructure import providers
from ..infrastructure.db.connection import get_session
from ..schemas import companies as sch
from ..schemas.filters_ import Location

router = APIRouter(
    prefix="/company",
    dependencies=[Depends(check_api_key)],
    tags=["Company"],
)


@router.get("/{company_id}", response_model=sch.View)
async def view_company(
    company_id: UUID,
    session: AsyncSession = Depends(get_session),
):
    try:
        return await providers.Company(session).get(company_id)
    except NoResultFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@router.post("", response_model=Page[sch.View])
async def list_companies(
    location: Location | None = None,
    session: AsyncSession = Depends(get_session),
):
    return await providers.Company(session).list(location=location)

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi_pagination import Page
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from ..dependencies import check_api_key
from ..infrastructure import providers
from ..infrastructure.db.connection import get_session
from ..schemas import buildings as sch
from ..schemas.companies import View as Company

router = APIRouter(
    prefix="/building",
    dependencies=[Depends(check_api_key)],
    tags=["Building"],
)


@router.get("", response_model=Page[sch.View])
async def list_buildings(
    session: AsyncSession = Depends(get_session),
):
    return await providers.Building(session).list()


@router.get("/{building_id}/companies", response_model=Page[Company])
async def list_building_companies(
    building_id: UUID,
    session: AsyncSession = Depends(get_session),
):
    try:
        building = await providers.Building(session).get(building_id)
    except NoResultFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return await providers.Company(session).list(building=building)

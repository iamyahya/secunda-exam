from typing import Annotated
from uuid import UUID

from geoalchemy2.elements import WKBElement
from geoalchemy2.shape import to_shape
from pydantic import BaseModel, BeforeValidator
from shapely.geometry.base import BaseGeometry


class Coords(BaseModel):
    lat: float
    lng: float

    @staticmethod
    def from_wkt(value: WKBElement) -> dict:
        point: BaseGeometry = to_shape(value)
        return dict(lat=point.y, lng=point.x)  # type: ignore


class View(BaseModel):
    id: UUID
    address: str
    coords: Annotated[
        Coords,
        BeforeValidator(Coords.from_wkt),
    ]

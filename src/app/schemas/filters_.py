from typing import Literal

from pydantic import BaseModel


class Location(BaseModel):
    lng: float
    lat: float
    distance: float
    shape: Literal["circle", "rectangle"]

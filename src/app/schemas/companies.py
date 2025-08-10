from uuid import UUID

from pydantic import BaseModel

from .buildings import View as Building
from .categories import View as Category


class View(BaseModel):
    id: UUID
    name: str
    phones: list[str]
    building: Building
    categories: list[Category]

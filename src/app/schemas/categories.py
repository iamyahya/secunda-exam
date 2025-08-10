from uuid import UUID

from pydantic import BaseModel


class View(BaseModel):
    id: UUID
    name: str

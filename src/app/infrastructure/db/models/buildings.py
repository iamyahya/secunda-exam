from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import DateTime
from sqlalchemy.dialects.postgresql import UUID as UUIDPG
from sqlalchemy.orm import Mapped, mapped_column

from ..utils import uuid7
from ._base import Base, Geography


class Building(Base):
    __tablename__ = "buildings"

    id: Mapped[UUID] = mapped_column(  # type: ignore
        UUIDPG(as_uuid=True), primary_key=True, default=uuid7
    )
    address: Mapped[str]
    coords: Mapped[Geography] = mapped_column(
        Geography(geometry_type="POINT", srid=4326)
    )
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc)
    )

from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import Column, DateTime, ForeignKey, Table
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.dialects.postgresql import UUID as UUIDPG
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..utils import uuid7
from ._base import Base
from .buildings import Building
from .categories import Category

CompanyCategory = Table(
    "company_categories",
    Base.metadata,
    Column("company_id", ForeignKey("companies.id")),
    Column("category_id", ForeignKey("categories.id")),
)


class Company(Base):
    __tablename__ = "companies"

    id: Mapped[UUID] = mapped_column(  # type: ignore
        UUIDPG(as_uuid=True), primary_key=True, default=uuid7
    )
    building_id: Mapped[UUID] = mapped_column(ForeignKey("buildings.id"))
    is_active: Mapped[bool] = mapped_column(default=True)
    name: Mapped[str]
    phones: Mapped[JSONB] = mapped_column(JSONB, default=[])
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc)
    )
    building = relationship(Building, lazy="joined")
    categories: Mapped[list[Category]] = relationship(secondary=CompanyCategory)

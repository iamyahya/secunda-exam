from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as UUIDPG
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..utils import uuid7
from ._base import Base


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[UUID] = mapped_column(  # type: ignore
        UUIDPG(as_uuid=True), primary_key=True, default=uuid7
    )
    parent_id: Mapped[UUID] = mapped_column(ForeignKey("categories.id"), nullable=True)
    name: Mapped[str]
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc)
    )
    parent: Mapped["Category"] = relationship(
        lazy="joined",
        innerjoin=False,
        remote_side=[id],
        back_populates="children",
    )
    children = relationship("Category", lazy="joined", innerjoin=False)

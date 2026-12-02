
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class DimensionMember(Base):
    __tablename__ = "dimension_members"

    __table_args__ = (
        UniqueConstraint(
            "dimension_id",
            "code",
            name="uq_dimension_members_dimension_code",
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    dimension_id: Mapped[int] = mapped_column(
        ForeignKey("dimensions.id"),
        nullable=False,
        index=True,
    )

    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("dimension_members.id"),
        nullable=True,
        index=True,
    )

    code: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    dimension: Mapped["Dimension"] = relationship()

    parent: Mapped["DimensionMember | None"] = relationship(
        remote_side="DimensionMember.id",
        back_populates="children",
    )

    children: Mapped[list["DimensionMember"]] = relationship(
        back_populates="parent",
    )

    def __repr__(self) -> str:
        return (
            f"DimensionMember(id={self.id!r}, "
            f"code={self.code!r}, "
            f"name={self.name!r})"
        )

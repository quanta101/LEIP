
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class ObservationDimension(Base):
    __tablename__ = "observation_dimensions"

    __table_args__ = (
        UniqueConstraint(
            "observation_id",
            "dimension_member_id",
            name="uq_observation_dimensions_observation_member",
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    observation_id: Mapped[int] = mapped_column(
        ForeignKey("observations.id"),
        nullable=False,
        index=True,
    )

    dimension_member_id: Mapped[int] = mapped_column(
        ForeignKey("dimension_members.id"),
        nullable=False,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    observation: Mapped["Observation"] = relationship()

    dimension_member: Mapped["DimensionMember"] = relationship()

    def __repr__(self) -> str:
        return (
            f"ObservationDimension("
            f"observation_id={self.observation_id!r}, "
            f"dimension_member_id={self.dimension_member_id!r})"
        )

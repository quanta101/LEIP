
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Date,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Observation(Base):
    __tablename__ = "observations"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    indicator_id: Mapped[int] = mapped_column(
        ForeignKey("indicators.id"),
        nullable=False,
        index=True,
    )

    dataset_release_id: Mapped[int] = mapped_column(
        ForeignKey("dataset_releases.id"),
        nullable=False,
        index=True,
    )

    reference_period: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    period_start: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    period_end: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    value: Mapped[Decimal | None] = mapped_column(
        Numeric(24, 6),
        nullable=True,
    )

    unit: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    observation_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="actual",
    )

    source_reference: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    notes: Mapped[str | None] = mapped_column(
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

    indicator: Mapped["Indicator"] = relationship()

    dataset_release: Mapped["DatasetRelease"] = relationship()

    def __repr__(self) -> str:
        return (
            f"Observation(id={self.id!r}, "
            f"reference_period={self.reference_period!r}, "
            f"value={self.value!r})"
        )

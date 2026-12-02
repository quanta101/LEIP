from datetime import date, datetime

from sqlalchemy import (
    Date,
    DateTime,
    ForeignKey,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class DatasetRelease(Base):
    __tablename__ = "dataset_releases"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    dataset_id: Mapped[int] = mapped_column(
        ForeignKey("datasets.id"),
        nullable=False,
        index=True,
    )

    release_code: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    release_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    reference_period_start: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    reference_period_end: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="acquired",
    )

    source_file_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    source_file_checksum: Mapped[str | None] = mapped_column(
        String(128),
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

    dataset: Mapped["Dataset"] = relationship(
        back_populates="releases"
    )

    def __repr__(self) -> str:
        return (
            f"DatasetRelease(id={self.id!r}, "
            f"release_code={self.release_code!r}, "
            f"status={self.status!r})"
        )

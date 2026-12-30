from models.base.base_model import BaseModel

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Numeric,Integer, String, DateTime, func, Boolean, false

from decimal import Decimal
from datetime import datetime


class Product(BaseModel):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    image: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )

    name: Mapped[str] = mapped_column(
        String(700),
        nullable=False,
        unique=True
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 0),
        nullable=False
    )

    stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    is_deleted: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=false(),
        default=False
    )
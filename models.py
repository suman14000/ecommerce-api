from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DECIMAL

from database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name = Column(
        String(100),
        nullable=False
    )

    description = Column(
        String(255)
    )

    price = Column(
        DECIMAL(10, 2),
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )
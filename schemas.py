from pydantic import BaseModel
from pydantic import Field


class ProductCreate(
    BaseModel
):

    product_name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str

    price: float = Field(
        gt=0
    )

    quantity: int = Field(
        ge=0
    )


class ProductUpdate(
    BaseModel
):

    product_name: str

    description: str

    price: float

    quantity: int
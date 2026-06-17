from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database import engine
from database import Base
from database import get_db

from models import Product

from schemas import ProductCreate
from schemas import ProductUpdate


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/products")
def add_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    new_product = Product(
        product_name=product.product_name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {
        "message": "Product Added Successfully",
        "id": new_product.id,
        "product_name": new_product.product_name,
        "description": new_product.description,
        "price": float(new_product.price),
        "quantity": new_product.quantity
    }


@app.get("/products")
def get_products(
    db: Session = Depends(get_db)
):

    products = db.query(Product).all()

    return products


@app.get("/products/{id}")
def get_product(
    id: int,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == id
    ).first()

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    return product


@app.put("/products/{id}")
def update_product(
    id: int,
    updated_product: ProductUpdate,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == id
    ).first()

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    product.product_name = updated_product.product_name
    product.description = updated_product.description
    product.price = updated_product.price
    product.quantity = updated_product.quantity

    db.commit()

    return {
        "message": "Product Updated Successfully"
    }


@app.delete("/products/{id}")
def delete_product(
    id: int,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == id
    ).first()

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    db.delete(product)
    db.commit()

    return {
        "message": "Product Deleted Successfully"
    }

    
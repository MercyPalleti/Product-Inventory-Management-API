from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
import sqlalchemy_models
from sqlalchemy.orm import Session
from database import session , engine
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    )

sqlalchemy_models.Base.metadata.create_all(bind=engine)

products =[
    Product(id=1, name="Laptop", price=1000, quantity=10, description="A high-performance laptop"),
    Product(id=2, name="Smartphone", price=500, quantity=20, description="A latest model smartphone"),
    Product(id=3, name="Tablet", price=300, quantity=15, description="A lightweight tablet"),
    Product(id=4, name="Headphones", price=150, quantity=30, description="Noise-cancelling headphones")
]


def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=session()
    count=db.query(sqlalchemy_models.Product).count()
    if count==0:
        for product in products:
            db.add(sqlalchemy_models.Product(**product.model_dump()))
        db.commit()

init_db()

@app.get("/")
def get_data():
    return "Hello World"


@app.get("/products")
def get_all_products(db: Session=Depends(get_db)):
    db_products=db.query(sqlalchemy_models.Product).all()

    return db_products

@app.get("/products/{id}")
def get_product(id: int,db: Session=Depends(get_db)):
    db_product = db.query(sqlalchemy_models.Product).filter(sqlalchemy_models.Product.id== id).first()
    if db_product:
        return db_product
    return "Product not found"

@app.post("/products")
def add_product(product: Product,db: Session=Depends(get_db)):
    db.add(sqlalchemy_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id:int, product:Product ,db: Session=Depends(get_db)):
    db_product = db.query(sqlalchemy_models.Product).filter(sqlalchemy_models.Product.id== id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated successfully"
    else :
        return "Product not found"

@app.delete("/products/{id}")
def delete_product(id: int,db: Session=Depends(get_db)):
    db_product = db.query(sqlalchemy_models.Product).filter(sqlalchemy_models.Product.id== id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    return "Product not found"

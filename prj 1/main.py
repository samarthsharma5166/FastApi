from fastapi import Depends, FastAPI
from models import Products
from database import session,engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)


proudcts = [
    Products(id=1,name="product 1",description="product 1 description",price=100,quantity=10),
    Products(id=2,name="product 2",description="product 2 description",price=200,quantity=20),
    Products(id=3,name="product 3",description="product 3 description",price=300,quantity=30),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Products).count()
    if count < 0:
        for product in proudcts:
            db.add(database_models.Products(**product.model_dump()))
        db.commit()
init_db()
@app.get("/")
def greet():
    return "Hello word"

@app.get("/products")
def get_product(db:Session = Depends(get_db)):
    db = session()
    db_products = db.query(database_models.Products).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        return db_product
    else:
        return {"error":"product not found"}

@app.post("/product")
def create_product(product:Products,db:Session = Depends(get_db)):
    db_product = db.add(database_models.Products(**product.model_dump()))
    db.commit()     
    return db_product


@app.put("/product/{id}")
def update_product(id:int,product:Products,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return db_product
    else:
        return {"error":"product not found"}


@app.delete("/product/{id}")
def delete_product(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message":"product deleted"}
    else:
        return {"error":"product not found"}
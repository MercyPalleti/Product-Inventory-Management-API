from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base=declarative_base()  #declarative_base() is a function from SQLAlchemy used to create a base class for defining database models. It provides a way to define tables and their relationships in an object-oriented manner.
class Product(Base):
    __tablename__="product"
    id =Column(Integer, primary_key=True, index=True)
    name =Column(String)
    price =Column(Float)
    quantity =Column(Integer)
    description =Column(String)
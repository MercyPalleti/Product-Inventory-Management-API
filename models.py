from pydantic import BaseModel
#Pydantic is a Python library that ensures the data you receive or send follows the correct type and structure. It is commonly used in FastAPI to define the shape of request and response data.


class Product(BaseModel): # BaseModel is a class from Pydantic that is used in FastAPI to define and validate data structures (like request body data).
    id: int
    name: str
    price: float
    quantity: int
    description: str


#4️⃣ Why BaseModel is important

#BaseModel helps with:

#✅ Data validation
#✅ Type checking
#✅ Automatic documentation (Swagger)
#✅ JSON ↔ Python conversion


#      Difference Between Pydantic BaseModel and SQLAlchemy Base
#| Feature    | Pydantic `BaseModel`          | SQLAlchemy `Base`       |
#| Purpose    | Data validation               | Database table creation |
#|Used for    | API request & response models | Database models         |
#| Works with | JSON data                     | Database tables         |
#| Library    | Pydantic                      | SQLAlchemy              |
#| Layer      | API layer                     | Database layer          |

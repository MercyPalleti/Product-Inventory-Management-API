from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


db_url= "postgresql://postgres:mercy123@localhost:5432/telusko-fast-api"
engine=create_engine(db_url)                                                   ## create_engine() is a function from SQLAlchemy used to connect your Python application to a database.
session=sessionmaker(autocommit=False, autoflush=False, bind=engine)           #A session is used to: 1. Insert data, 2.Update data, 3.Delete data, 4.Query data







#flush means sending changes to the database before commit.
#This connects the session to the database engine created by: create_engine().

#6️⃣ Simple Analogy

#Think of it like this:

#Database → house 🏠

#create_engine() → road connecting you to the house 🚗

#session → you entering the house and doing work inside 🛠️
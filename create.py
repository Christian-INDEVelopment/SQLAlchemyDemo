#importing dependancies

from sqlalchemy import Table, Column, Integer, String, MetaData
from sqlalchemy import create_engine


#linking to db.db and echoing the changes to the console
engine = create_engine('sqlite:///db.db', echo = True)
meta = MetaData()

#defining students table
students = Table(
   'students', meta, 
   Column('id', Integer, primary_key = True), 
   Column('name', String), 
   Column('lastname', String), 
)

#creating students table
meta.create_all(engine)

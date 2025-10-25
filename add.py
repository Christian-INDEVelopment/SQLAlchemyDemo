#importing dependancies

from sqlalchemy import create_engine
from create import students

#linking to db.db and echoing the changes to the console
engine = create_engine('sqlite:///db.db', echo = True)

#connecting to session
connect = engine.connect()

#inserting "Nate" at the last index + 1, which is 1
insert = students.insert().values(name = 'Nate', lastname = 'Brown')
result = connect.execute(insert)

#inserting "Sky" at the last index + 1, which is 2
insert = students.insert().values(name = 'Sky', lastname = 'Orange')
result = connect.execute(insert)  

#commiting and closing session
connect.commit()
connect.close()

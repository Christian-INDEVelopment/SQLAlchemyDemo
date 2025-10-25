#importing dependancies

from sqlalchemy import create_engine
from create import students

#linking to db.db and echoing the changes to the console
engine = create_engine('sqlite:///db.db', echo = True)

#connecting to session
connect = engine.connect()

insert = students.update().where(students.c.lastname=='Orange').values(lastname='Yellow')
result = connect.execute(insert)

#commiting and closing session
connect.commit()
connect.close()

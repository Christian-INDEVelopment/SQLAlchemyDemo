#importing dependancies

from sqlalchemy import create_engine
from create import students

#linking to db.db and echoing the changes to the console
engine = create_engine('sqlite:///db.db', echo = True)

#connecting to session
connect = engine.connect()

#deleting the user at index 1
delete = students.delete().filter_by(id = 1)
result = connect.execute(delete)

#deleting the user at index 2
delete = students.delete().filter_by(id = 2)
result = connect.execute(delete)  

#commiting and closing session
connect.commit()
connect.close()

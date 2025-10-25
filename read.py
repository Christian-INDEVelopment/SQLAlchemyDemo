#importing dependancies

from sqlalchemy import create_engine
from create import students

#linking to db.db and echoing the changes to the console
engine = create_engine('sqlite:///db.db', echo = True)

#connecting to session
connect = engine.connect()

#selecting * in students and assigning it to result
selection = students.select()
result = connect.execute(selection)

#looping through * in the selection
for r in result:
   print(r)
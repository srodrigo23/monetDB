import pymonetdb

connection = pymonetdb.connect(
  username="voc",
  password="voc",
  hostname="localhost",
  database="voc"
)

cursor = connection.cursor()
cursor.execute('SELECT * FROM voc.voyages')

[print( row ) for row in cursor.fetchall() ]
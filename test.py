import sqlite3
con = sqlite3.connect("trains.db")
cur = con.cursor()
statement = "SELECT * FROM user"
cur.execute(statement)
print(cur.fetchall())
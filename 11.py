import sqlite3

connection = sqlite3.connect("my_test_database.db", 5)
cur = connection.cursor()


cur.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER, name TEXT, mark INTEGER);")
connection.commit()

cur.execute("INSERT INTO students (id, name, mark) VALUES (1, 'Олексій', 11);")
cur.execute("INSERT INTO students (id, name, mark) VALUES (2, 'Андрій', 10);")
cur.execute("INSERT INTO students (id, name, mark) VALUES (3, 'Марія', 12);")
connection.commit()

cur.execute("UPDATE students SET mark = 12 WHERE id = 2;")
connection.commit()

cur.execute("DELETE FROM students WHERE id = 1;")
connection.commit()

cur.execute("SELECT id, name, mark FROM students;")
res = cur.fetchall()
print("Дані з бази даних:")
print(res)

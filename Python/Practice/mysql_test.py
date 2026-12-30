import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@desh0309",
    database="semester_test"
)

if connection.is_connected():
    print("MySQL Connected Successfully!")

cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

records = cursor.fetchall()

for row in records:
    print(row)

cursor.close()
connection.close()
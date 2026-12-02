import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        port=3307,
        user = 'root',
        password = 'Atharva@01',
        database = 'employeedb'
        )

    if connection.is_connected():
        cursor = connection.cursor()
        insert_query = "INSERT INTO Employees (FirstName, LastName, Email, Salary, Gender, DepartmentID) VALUES('Raj', 'Kumar', 'raj.kumar@example.com', 50000, 'M', 1)"
        cursor.execute(insert_query)
        connection.commit()
except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")
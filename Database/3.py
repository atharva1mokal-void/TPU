import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        port=3307,
        user = 'root',
        password = 'Atharva@01',
        database = 'unidb'
        )
    if connection.is_connected():
        cursor = connection.cursor()
        # insert_query = """INSERT INTO students (student_id, student_name, gender, city, dept_id, admission_year) 
        # VALUES (%s, %s, %s, %s, %s, %s)"""
        # values = (121, 'sairaj Mhatre', 'Male', 'satara', 2, 2022)
        # cursor.execute(insert_query, values)
        # connection.commit()
        # print("Record inserted successfully into students table")

        # update = """UPDATE students SET student_name = %s, gender = %s WHERE student_id = %s"""
        # values = ('Saisha Mhatre', 'Female', 121)
        # cursor.execute(update, values)
        # connection.commit()
        # print("Record updated successfully in students table")
        cursor.execute("SELECT * FROM students")    
        records = cursor.fetchall()
        for data in records:
                    print(data)
        

       



    
except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")
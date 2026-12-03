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

    # if connection.is_connected():
    #     cursor = connection.cursor()
        # insert_query = "INSERT INTO Employees (FirstName, LastName, Email, Salary, Gender, DepartmentID) VALUES('Raj', 'Kumar', 'raj.kumar@example.com', 50000, 'M', 1)"
        # insert_query = """INSERT INTO departments
        # (DepartmentID, DepartmentName, Location)
        # VALUES (%s, %s, %s)"""
        # values = (7, 'AIML', 'New York')
        # cursor.execute(insert_query, values)
        # connection.commit()

    # insert_query = """INSERT INTO departments
    #             (DepartmentID, DepartmentName, Location)
    #             VALUES (%s, %s, %s)"""
    # values = [
    #         (9, 'Data', 'Los Angeles'),
    #         (10, 'Cloud Computing', 'Chicago')]
    # cursor.executemany(insert_query, values)
    # connection.commit()


    # if connection.is_connected():
    #     cursor = connection.cursor()
    #     update_query = """UPDATE Employees
    #                     SET Salary = %s
    #                     WHERE EmployeeID = %s"""
    #     cursor.execute(update_query, (2500000, 1))
    #     connection.commit()

    # if connection.is_connected():
    #     cursor = connection.cursor()
    #     delete_query = """DELETE FROM Employees
    #                     WHERE EmployeeID = %s"""
    #     cursor.execute(delete_query, (13,))
    #     connection.commit()

    # if connection.is_connected():
    #     cursor = connection.cursor()
    #     cursor.execute("SELECT * FROM Employees")
    #     records = cursor.fetchall()
    #     for data in records:
    #         print(data)

    # if connection.is_connected():
    #         cursor = connection.cursor()
    #         cursor.execute("SELECT * FROM departments WHERE location = 'Delhi'")
    #         records = cursor.fetchall()
    #         for data in records:
    #             print(data)




    # if connection.is_connected():
    #     cursor = connection.cursor()
    #     drop_query = """DROP TABLE IF EXISTS EMPLOYEES"""
    #     cursor.execute(drop_query)
    #     connection.commit()
    if connection.is_connected():
        cursor = connection.cursor()
    query = """
    SELECT e.FirstName, e.LastName, p.ProjectName
    FROM Employees e
    JOIN Employee_Project ep ON e.EmployeeID = ep.EmployeeID
    JOIN Projects p ON ep.ProjectID = p.ProjectID;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    for first_name, last_name, project_name in results:
        print(f"{first_name} {last_name} = {project_name}")

    cursor.execute("Select * from employees order by firstname")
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
# student_dict = {
#     "roll_no": 12,
#     "name": "ram",
#     "std": 9,
#     "marks": 90,
#     "marks": 95
# }
# print(student_dict)

# roll= student_dict["roll_no"]
# print("Roll No:", roll)

#using get method to access value of key
# roll_get = student_dict.get("roll_no")
# print("Roll No by using get fn :", roll_get)
#  #adding new key-value pair
# student_dict["school"] = "ABC School"
# print("After adding school:", student_dict)

# #printing all keys
# print("All keys:", student_dict.keys())

# #printing all values
# print("All Values:", student_dict.values())

# student_dict["marks"] = 100
# print("After updating marks:", student_dict)

# for key in student_dict.keys():
#    print(key)

# for values in student_dict.values():
#    print(values)



 # Create a new dictionary - employees
# employees = {
#     "emp_id": 101,
#     "emp_name": "Red",
#     "emp_dept": "Engineering",
#     "emp_salary": 65000,
#     "emp_exp": 3
# }
# print("Dict", employees)

# # Q1. Add new key-value pair emp_joinDt : 2025
# employees["emp_joinDt"] = 2025
# print("Joining Date", employees)

# #  Print employees dept 
# print("Department:", employees["emp_dept"])

# #  Print all keys one by one
# print("\nKeys:")
# for key in employees.keys():
#     print(key)

# # Print all values one by one
# print("\nValues:")
# for value in employees.values():
#     print(value)



# countries = {
#     "India": "New Delhi",
#     "Japan": "Tokyo",
#     "France": "Paris",
#     "Brazil": "Brasília",
#     "Australia": "Canberra",
#     "America": "Washington DC"
# }

# # Print the entire dictionary
# print("Dictionary:", countries)

# # Print all keys
# print("\nKeys:")
# for key in countries.keys():
#     print(key)

# # Print all values
# print("\nValues:")
# for value in countries.values():
#     print(value)


# def get_capital(country_map, country_name):
#     return country_map.get(country_name, "Not found")


# user_country = input("\nEnter Country name: ").strip()
# capital = get_capital(countries, user_country)
# print("Capital =", capital)



# student_dict = {
#     "roll_no": 12,
#     "name": "ram",
#     "std": 9,
#     "marks": 90
# }

# search_name = input("Enter student name: ").strip().lower()

# if search_name == student_dict["name"].lower():
#     print("Marks:", student_dict["marks"])
# else:
#     print("Student not found.")


student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# i) Display the complete dictionary
print("Complete dictionary:", student)

# ii) Display the student's age using the key 'Age'
print("Student's Age:", student["Age"])



products = {
    'Laptop': 50000,
    'Mouse': 500,
    'Keyboard': 1000
}

# i) Display the price of Mouse
print("Price of Mouse:", products['Mouse'])

# ii) Update price of Keyboard to 1200
products['Keyboard'] = 1200
print("Updated products:", products)

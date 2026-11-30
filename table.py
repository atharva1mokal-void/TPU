# table creation
# A = int(input("Enter your no: "))
# for i in range(1,11):
#     print(A,"*",i,"=", A*i)

# Swap the no
# a = int(input("Enter no 1: "))
# b = int(input("Enter no 2: "))
# print("Before swapping: a =", a, "b =", b)

# a, b = b, a
# print("After swapping: a =", a, "b =", b)

# Finding the greatest no of 3 given no
# a = int(input("Enter no 1: "))
# b = int(input("Enter no 2: "))
# c = int(input("Enter no 3: "))  
# if a > b and a > c:
#     print(a, "is the greatest no")
# elif b > a and b > c:
#     print(b, "is the greatest no")
# else:
#     print(c, "is the greatest no")  

# conversion of temperature c to f
# c= float(input("Enter temperature in celsius: "))
# f = (c * 1.8) + 32
# print("Temperature in Fahrenheit:", f)

# conversion of temperature f to c
# F = float(input("Enter temperature in Fahrenheit: "))
# C = (F - 32) / 1.8
# print("Temperature in Celsius:", C)

# Vowels counter from user input string and prit unique vowels only
# list =[]
# string = input("Enter a string: ").lower()
# vowels = "aeiou"
# count = 0
# for char in string:
#     if char in vowels:
#         if char not in list:
#              print(char)
#              list.append(char)
#         count += 1
# print("Number of vowels in the string:", count)
# print("Vowels in the string:", set(list))


# printin no divisible by 5
# num_list = [34,45,44,95,85,77,126,520]
# list = [] 
# for i in num_list:
#     if i%5==0:
#       if i not in list:
#        list.append(i)
# print(list)

# printing unique wlwmwnt from list
# n_list = [33,22,22,52,44,44,85,86,85]
# lst_1 = list(set(n_list))
# print(lst_1)


# print leap year
# Year = int(input("Enter Your Desired Year To check Leap Year: "))

# if (Year % 400 == 0):
#     print(Year, "is leap")
# else:
#     print(Year, "is not leap")


# print no pyramid
# for i in range(0, 5):
#     for j in range(0, i + 1):
#         print(j, end=" ")
#     print()

# #print * pyramid 
# for i in range(0, 5):
#     for j in range(0, i + 1):
#         print("*", end=" ")
#     print()

# for row in range(0, 5):
#     for num in range(row):
#         print(row , end=" ")
#     print()

# #reverse a no with using string slicing and while loop
# num = int(input("Enter a number: "))  
# str_num = str(num)
# reversed_num = str_num[::-1]
# print("Reversed number:", reversed_num)

# #reverse no without using string slicing
# num = int(input("Enter a number: "))
# reverse = 0
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# print("Reversed number:", reverse)

# Palindrome Checker

# text = input("Enter a string: ")

# # Remove spaces and convert to lowercase
# text = text.replace(" ", "").lower()

# if text == text[::-1]:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")


# num = int(input("Enter a number: "))
# sum = 0
# for i in range(1,num):
#     sum=sum+i
# print("Sum of all numbers from 1 to", num, "is:", sum)


# list = [225,12,55,86,666,78,455]
# largest = list[0]

# for num in list:
#     if num > largest:
#         largest = num

# print("Largest number is:", largest)


# list = [225,12,55,86,666,78,455]
# smallest = list[0]

# for num in list:
#     if num <smallest:
#         smallest = num

# print("Largest number is:", smallest)


# numbers = [10, 15, 22, 33, 40, 51, 60]
# even_count = 0
# odd_count = 0
# for num in numbers:
#     if num % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1
# print(numbers)
# print("Even numbers:", even_count)
# print("Odd numbers:", odd_count)


# n1 = 10
# n2 = 20

# def addition(n1, n2):
#     print("Sum =", n1 + n2)

# def subtraction(n1, n2):
#     print("Difference =", n1 - n2)

# def multiplication(n1, n2):
#     print("Product =", n1 * n2)

# def division(n1, n2):
#     if n2 != 0:
#         print("Quotient =", n1 / n2)
#     else:
#         print("Division by zero is not allowed")

# addition(n1, n2)
# subtraction(n1, n2)
# multiplication(n1, n2)
# division(n1, n2)


# conversion of temperature f to c using def
# F = float(input("Enter temperature in Fahrenheit: "))
# def temp():
#     C = (F - 32) / 1.8
#     return C
# celsius = temp()
# print(f"Temperature in Celsius: {celsius:.2f}")


#area of circle
# r=float(input("Enter Radius: "))
# def area():
#     A=  3.14159265 * (r*2)
#     return A
# Area= area()
# print(f"Temperature in Celsius: {Area:.2f}")


# def simple_interest(principal, time, rate=6.0):
#     si = (principal * rate * time) / 100
#     return si


# p = float(input("Enter principal amount (₹): "))
# t = float(input("Enter time duration (in years): "))

# interest = simple_interest(p, t)
# print(f"Simple Interest at 5% rate: ₹{interest:.2f}")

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



student_dict = {
    "roll_no": 12,
    "name": "ram",
    "std": 9,
    "marks": 90
}

search_name = input("Enter student name: ").strip().lower()

if search_name == student_dict["name"].lower():
    print("Marks:", student_dict["marks"])
else:
    print("Student not found.")


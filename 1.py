"""print("Hello World")

a = int(input("Enter No. 1: "))
b = int(input("Enter No. 2: "))

if a > b:
    print("No. 1 is greater")
elif b > a:
    print("No. 2 is greater")
else:
    print("Both numbers are equal")"""

"code to see if a person is eligible to vote or not"
"""A = int(input("Enter YOUR AGE: "))
criteria = 18
if A >= criteria:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")"""

'''min_balance = 5000
balance = 8000
withdraw = int(input("Enter the amount you want to withdraw: "))
if withdraw <= 0:
    print("Invalid withdrawal amount. Please enter a positive value.")
    print("Your balance remains:", balance)
elif withdraw <= balance:
    balance -= withdraw
    if min_balance <= balance:
        print("Transaction successful. Your new balance is:", balance)
    else:
        print("Transaction failed. Your balance is below the minimum required.")
        balance += withdraw  # Revert the withdrawal
        print("Your balance remains:", balance)   '''   

'''try:
    a = int(input("Enter No. 1: "))
    b = int(input("Enter No. 2: "))
    print("Invalid input. Please enter valid integers.")
    option = input("Enter the operation you want to perform (+, -, *, /): ")
    
    if option == "+":
        result = a + b
        print("The sum of", a, "and", b, "is:", result)
    elif option == "-":
        result = a - b
        print("The difference of", a, "and", b, "is:", result)
    elif option == "*":
        result = a * b
        print("The product of", a, "and", b, "is:", result)
    elif option == "/":
        try:
            result = a / b
            print("The quotient of", a, "and", b, "is:", result)
        except ZeroDivisionError:
            print("Division by zero is not allowed.")
    else:
        print("Invalid operation. Please enter a valid option (+, -, *, /).")
except ValueError:
    print("Invalid input. Please enter valid integers.")'''




'''try:
  num = int(input("Enter any number : "))
  100 / num
  print("result = ", result)
except ZeroDivisionError:
  print("Dont enter 0 , it will give an error")
except ValueError:
  print("Please enter numeric value.")
except NameError:
  print("Variable is not declared.")
finally:
  print("This is finally block, it will execute no matter what.")'''

# for x in range(5):
#     print("Hello World")

# sum = 0
# for x in range(10, 21):
#   sum = sum + x
#   print("The sum of numbers from 10 to 20 is:", sum)


# for x in range(10, 22, 2):
#   print(x)

# for x in range(10, 22):
#   if x % 2 != 0:
#     print(x)

# student_list = ["neha", "amit", "john", "seema"]
# print(student_list[-2])
# student_list[-2] = "rahul"
# print(student_list)
# for student in student_list:    
#  print(student)


# elist=["Prathamesh","Rohit","Sakshi","Riya","Ash","Serena","Misty","Brock","Team Rocket"]
# print(elist)
# for E in elist:
#     print(E)
# elist.append("Red")
# print(elist)
# elist.remove("Ash")
# print(elist)
# elist.insert(3,"Sharmishtha")
# print(elist)
# elist.sort()
# print(elist)
# elist.reverse()
# print(elist)
# elist.pop(5)
# print(elist)



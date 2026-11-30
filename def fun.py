def check_balance(balance):
    print("Current balance:", balance)

def deposit(balance, amount):
    if amount <= 0:
        print("Enter a positive amount.")
        return balance
    balance += amount
    print("Deposited. New balance:", balance)
    return balance


def withdraw(balance, amount):
    if amount <= 0:
        print("Enter a positive amount.")
        return balance
    if amount > balance:
        print("Insufficient balance.")
        return balance
    balance -= amount
    print("Withdrawn. New balance:", balance)
    return balance


def bank_app(balance=100000):

    while True:
        try:
            choice = input("\n1.Balance  2.Deposit  3.Withdraw  4.Exit: ")
        except ValueError:
            print("Please enter a valid number.")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":  
            amt = int(input("Deposit amount: "))
            balance = deposit(balance, amt)
        elif choice == "3":
            amt = int(input("Withdraw amount: "))
            balance = withdraw(balance, amt)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")
  
       


bank_app()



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


# def calculate_grade(marks):
#     if marks >= 90:
#         return "A"
#     elif marks >= 75:
#         return "B"
#     elif marks >= 50:
#         return "C"
#     else:
#         return "F"

# # Example usage
# print("Grade:", calculate_grade(82))


def reverse_number(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    reversed_num = 0
    
    while num > 0:
        digit = num % 10
        reversed_num = (reversed_num * 10) + digit
        num //= 10
        
    return sign * reversed_num

# Example usage
print("Reversed:", reverse_number(12345))
class Calculation:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b == 0:
            return "Cannot divide by zero"
        return self.a / self.b


# Creating 4 objects for different operations

a = int(input("Enter a no: "))
b = int(input("Enter next no: "))
c1 = Calculation(a, b)
c2 = Calculation(a, b)
c3 = Calculation(a ,b )
c4 = Calculation(a, b )

print("Addition :", c1.add())
print("Subtraction :", c2.subtract())
print("Multiplication :", c3.multiply())
print("Division :", c4.divide())
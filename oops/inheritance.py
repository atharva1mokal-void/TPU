import math


class shape:  # parent class
    def calc_area(self):
        pass

    def calc_peri(self):
        pass


class Circle(shape):  # child class
    def __init__(self, r):
        self.r = r

    def calc_area(self):
        return math.pi * self.r * self.r

    def calc_peri(self):
        return 2 * math.pi * self.r


r = int(input("Enter the desired value: " ))
c1 = Circle(r)
c_area = round(c1.calc_area(), 2)
c_peri = round(c1.calc_peri(), 2)

print("Area of circle =", c_area)
print("perimeter of circle =", c_peri)



class Rectangle(shape):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def calc_areaa(self):
        return self.a*self.b
    def calc_perii(self):
        return (2*self.a)+(2*self.b)

a = int(input("Enter S1: "))
b = int(input("Enter S2: "))
c2 = Rectangle(a,b)
r_area = round(c2.calc_areaa(),2)
r_peri = round(c2.calc_perii(), 2)

print("Area of Rect: ",r_area)
print("Peri of Rect: ",r_peri)



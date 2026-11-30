import math
class Circle:

  def __init__(self, radius):
    self.radius = radius

  def area(self):
    return math.pi * self.radius * self.radius


r = float(input("Enter radius: "))
c = Circle(r)
print("Area =", f"{c.area():.2f}")

class Circle:

  def __init__(self, radius):
    self.radius = radius

  def area(self, pi=3.14):
    return pi * self.radius * self.radius


r = float(input("Enter radius: "))
c = Circle(r)
print("Area =", c.area())

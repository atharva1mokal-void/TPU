class Animal:
    def get_legs(self):
        pass

    def get_name(self):
        pass


class Dog(Animal):
    def __init__(self, legs=4):
        self.legs = legs

    def get_legs(self):
        return self.legs

    def get_name(self):
        return "Dog"


# Create an instance of Dog
d = Dog()

# Call the methods on the instance 'd'
print("Animal name:", d.get_name())
print("No of legs dog has:", d.get_legs())
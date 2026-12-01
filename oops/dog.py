class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print(f"Name: {self.name}, Breed: {self.breed}")


# Creating 5 Dog objects
dog1 = Dog("Bruno", "Labrador")
dog2 = Dog("Simba", "German Shepherd")
dog3 = Dog("Moti", "Indian Spitz")
dog4 = Dog("Bella", "Beagle")
dog5 = Dog("Rocky", "Golden Retriever")

# Printing all 5 objects
for dog in [dog1, dog2, dog3, dog4, dog5]:
    dog.display()
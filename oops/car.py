class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display_details(self):
        print(f"Name: {self.name}, Brand: {self.brand}, Color: {self.color}, Year: {self.year}")
        if self.year < 2000:
            print(f"{self.name} should go in scrap")


# Example usage
car1 = Car("Ambassador", "Hindustan", "White", 1995)
car2 = Car("Nexon", "Tata", "Red", 2023)

car1.display_details()
car2.display_details()
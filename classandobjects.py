# class Car: 
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def describe(self):
#         print(self.brand, self.color)


# car1 = Car("Toyota", "Red")
# car2 = Car("Honda", "Blue")
# car1.describe()
# car2.describe()
# print(car1.brand)


class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print(f"{self.name} is {self.age} years old.")


human1 = Human("Riddh", 20)
human1.describe()
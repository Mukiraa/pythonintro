class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name", self.name)
        print("Age", self.age)
    def year_of_birth(self):
        return 2026 - self.age
student1 = Student("Andrew", 19)
student2 = Student("Esther", 21)
student1.display()
student2.display()
print(student1.year_of_birth())
print(student2.year_of_birth())
class Car:
    def __init__(self, brand, color,price):
        self.brand = brand
        self.color = color
        self.__price = price
        # encapsulation
    def show(self):
        print("Brand:", self.brand)
        print("Color:", self.color)
    class ElectricCar(Car):
        pass
        def show(self):
            print("Electric Car:" , self.brand)
            
    
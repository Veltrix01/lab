#2026.02.11
#Name:Usukhbayar
#ID:2026016
#  cLass employees:

class Car:
    def __init__(self, brand, year, speed):
        self.brand = brand      
        self.year = year        
        self.speed = speed      

  
    def accelerate(self):
        self.speed += 10
        print(f"{self.brand} {self.speed} km/h.")

   
    def brake(self):
        self.speed -= 5
        print(f"{self.brand} {self.speed} km/h.")


car1 = Car("BMW", 2022, 60)
car2 = Car("Toyota", 2020, 40)
car3 = Car("Tesla", 2023, 80)

car1.accelerate()
car2.brake()
car3.accelerate()


# 2026.02.23
#Name=Usukhbayar
#iD=2026016

# class Warrior:
#    def __init__(self,name,health=155):
#       self.name=name
#       self.health=health
# def attack (self):
#         print(f"{self.name} {self.health} ")
# class Mage:
#    def __init__(self,name,health=30):
#       self.name=name
#       self.health=health 
# def attack (self):
#         print(f"{self.name} {self.health} ")
# class Hunter:
#     def __init__(self,name,health=50):
#         self.name=name
#         self.health=health     
#     def attack (self):
#         print(f"{self.name} {self.health} ")
# class Druid:
#     def __init__(self,name,health=300):
#         self.name=name
#         self.health=health
#     def attack (self):
#         print(f"{self.name} {self.health} ")
# warrioar1=Warrior("Balmond",155,)
# mage=Mage("Crystal",30)
# hunter=Hunter("phantom",50)
# druid=Druid("Drago",300)

class Character:
    def __init__(self,name,health):
        self.name=name
        self.health=health
class Warrior(Character):
    def attack(self):
        print(f"Warrior {self.name} swings sword!\nHealth is {self.health}")
class Mage(Character):
    def attack(self):
        print(f"Mage {self.name} fire in the hole!\nHealth is {self.health}")
class Druid(Character):
    def attack(self):
        print(f"Druid {self.name}uses shield!\n Health is {self.health} ")
warrior1=Warrior("Balmond",155)
mage1=Mage("Crystal",30)
druid1=Druid("Drago",300)
warrior1.attack()
mage1.attack()
druid1.attack()



        
        


      




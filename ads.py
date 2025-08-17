# class Skill:
#     def __init__(self,name, level,type):
#         self.name = name
#         self.level = level
#         self.type = type
# class Pet:
#     def __init__(self,name,hunger,happiness,energy,is_alive):
#         self.name = name
#         self.hunger = hunger
#         self.happiness = happiness
#         self.energy = energy
#         self.is_alive = True
#     def feed(self,amount):
#         if amount >= self.hunger:
#             self.hunger = 0
#         elif amount <= self.hunger:
#             self.hunger -= amount
#         if self.energy + amount / 2 > 100:
#             self.energy = 100
#         elif self.energy + amount / 2 < 100:
#             self.energy += amount / 2
#         print(f"Голод питомца уменьшился на: {amount}\nГолод питомца равен: {self.hunger}\nЭнергия питомца увеличилась на: {amount / 2}\nЭнергия питомца равна: {self.energy}")
#     def play(self,duration):
#         if self.happiness + duration > 100:
#             self.happiness = 100
#         elif self.happiness + duration < 100:
#             self.happiness += duration
#         if self.energy - duration < 0:
#             self.energy = 0
#         elif self.energy - duration < 0:
#             self.energy -= duration
#         if self.hunger + duration / 3 > 100:
#             self.hunger = 100
#         elif self.hunger + duration / 3 < 100:
#             self.hunger += duration / 3
#         print(f"Счастье питомца увеличилось на: {duration}\nСчастье питомца равно: {self.happiness}\nЭнергия питомца уменьштлась на: {duration}\nЭнергия питомца равна: {self.energy}\nГолод питомца увеличился на: {duration / 3}\nГолод питомца равен: {self.hunger}")
#     def sleep(self,duration):
#         if self.energy + duration > 100:
#             self.energy = 100
#         elif self.energy + duration < 100:
#             self.energy += duration
#         if self.hunger + duration / 4 > 100:
#             self.hunger = 100
#         elif self.hunger + duration / 4 < 100:
#             self.hunger += duration / 4
#         if self.happiness - duration / 5 < 0:
#             self.happiness = 0
#         elif self.happiness - duration / 5 > 0:
#             self.happiness -= duration / 5
#         print()


# class Character:
#     def __init__(self,name,character_class):
#         self.name = name
#         self.level = 1
#         self.character_class = character_class
#         self.skills = []
#         self.equipments = []
#     def add_skill(self,skill):
#         self.skills.append(skill)
#         return self.skills
#     def add_equipment(self,equipment):
#         self.equipments.append(equipment)
#         return self.equipments
#     def res(self):
#         print(f"Имя персонажа: {self.name}\nЛевел персонажа: {self.level}\nКласс персонажа: {self.character_class}")
#         for i in self.skills:
#             print(f"Название скилла: {i.name}\nЛевел скилла: {i.level}\nТип скилла: {i.type}")
#         for i in self.equipments:
#             print(f"Название обмундтрования: {i.name}\nЛевел обмундтрования: {i.level}\nТип обмундтрования: {i.type}")
# class Product:
#     def __init__(self,name ,price,quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#     def display_product(self):
#         print(f"Название-{self.name}\nЦена-{self.price}\nКоличество-{self.quantity}")
#     def update_price(self,new_price):
#         self.price = new_price
#     def update_quantity(self,new_quantity):
#         self.quantity = new_quantity
class Task:
    def __init__(self,description,priority):
        self.description = description
        self.priority = priority
        self.is_completed = False
    def __str__(self):
        return f'{self.description} Приоритет: {self.priority}, Завершена: {self.is_completed}'
    def mark_completed(self):
        self.is_completed = True
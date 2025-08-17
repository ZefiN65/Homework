# import random
# from ads import Skill
# from asd import Character
# from dsa import Equipment
# mas = []
# masskill = ["Магический", "Боевой"]
# masequipment = ["Шлем","Броня","Поножи","Обувь"]
# while True:
#     print("1.создать персонажа\n2.добавить скиллы\n3.добавить обмундирование\n4.Вывести всю информацию о персонаже\n0.выход")
#     vibor = int(input())
#     if vibor == 1 and 1 not in mas:
#         name = input("Введите имя персонажа")
#         character_class = input("Введите класс персонажа")
#         character = Character(name,character_class)
#         mas.append(vibor)
#     elif vibor == 2 and 1 in mas:
#         name = input("Введите название скилла")
#         level = random.randint(1,100)
#         type = random.choice(masskill)
#         skill = Skill(name,level,type)
#         character.add_skill(skill)
#     elif vibor == 3 and 1 in mas:
#         name = input("Введите название брони")
#         level = random.randint(1,100)
#         type = random.choice(masequipment)
#         equipment = Equipment(name,level,type)
#         character.add_equipment(equipment)
#     elif vibor == 4:
#         character.res()
#     elif vibor == 0:
#         break
# from asd import Product
# from dsa import Warehouse
# products = {}
# warehouse = Warehouse(products)
# while True:
#     vibor = int(input("1.Создать продукт\n2.Обновить цену товара\n3.Обновить количество товара\n4.Удалить товар со склада\n5.Найти товар на складе\n6.Вывести информацию о всех товарах\n7.Вывести общую стоим ость товаров на складе\n8.Выход\n"))
#     if vibor == 1:
#         name = input("Введите название товара")
#         price = float(input("Введите стоимость товара"))
#         quantity = int(input("Введите количество товара"))
#         product = Product(name,price,quantity)
#         warehouse.add_product(product)
#     elif vibor == 2:
#         warehouse.display_all_products()
#         name = input("Введите имя товара: ")
#         if name in warehouse.products:
#             new_price = float(input("Введите новую цену"))
#             warehouse.products[name].update_price(new_price)
#     elif vibor == 3:
#         warehouse.display_all_products()
#         name = input("Введите имя товара: ")
#         if name in warehouse.products:
#             new_quantity = int(input("Введите новое количество"))
#             warehouse.products[name].update_quantity(new_quantity)
#     elif vibor == 4:
#         product_name = input("Введите название товара")
#         warehouse.remove_product(product_name)
#     elif vibor == 5:
#         product_name = input("Введите название товара")
#         warehouse.get_product(product_name)
#     elif vibor == 6:
#         warehouse.display_all_products()
#     elif vibor == 7:
#         warehouse.total_value()
#     elif vibor == 8:
#         break
from asd import Task
from dsa import TaskManager
taskManager = TaskManager([])
while True:
    vibor = int(input("1.Создать задачу\n2.Изменить готовность задачи\n3.Удалить задачу из списка задач по описанию\n4.Вывести все задачи в списке задач\n5.Вывести на экран все завершенные задачи\n0.Выход\n"))
    if vibor == 1:
        description = input("Введите описание задачи")
        priority = int(input("Введите значение задачи от 1 до 10"))
        task = Task(description,priority)
        taskManager.add_task(task)
    elif vibor == 2:
        taskManager.asd()
        chislo = int(input("Введите число"))
        taskManager.tasks[chislo - 1].mark_completed()
    elif vibor == 3:
        description = input("Введите описание")
        taskManager.remove_task(description)
    elif vibor == 4:
        taskManager.view_tasks()
    elif vibor == 5:
        taskManager.view_completed_tasks()
    elif vibor == 0:
        break

# class Equipment
#     def __init__(self,name, level,type)
#         self.name = name
#         self.level = level
#         self.type = type
# class Warehouse:
#     def __init__(self,products):
#         self.products = products
#     def add_product(self,product):
#         if product.name not in self.products:
#             self.products[product.name] = product
#     def remove_product(self,product_name):
#         if product_name in self.products:
#             del self.products[product_name]
#     def get_product(self,product_name):
#         if product_name in self.products:
#             self.products[product_name].display_product()
#     def display_all_products(self):
#         for key, value in self.products.items():
#             value.display_product()
#     def total_value(self):
#         sum = 0
#         for key,value in self.products.items():
#             sum = value.price * value.quantity
#         print(f"Общая Сумма;) : {sum}")
class TaskManager:
    def __init__(self,tasks):
        self.tasks = tasks
    def add_task(self, task):
        self.tasks.append(task)
    def remove_task(self, description):
        for i in self.tasks:
            if i.description == description:
                self.tasks.remove(i)
    def view_tasks(self):
        for i in self.tasks:
            res = i.__str__()
            print(res)
    def view_completed_tasks(self):
        for i in self.tasks:
            if i.is_completed == True:
                print(i.__str__())
    def asd(self):
        chislo = 0
        for i in self.tasks:
            chislo += 1
            print(f"{chislo} {i.description}")



# ===========OOP===========

"""
ООП - 
класс- это чертеж по которому строится обьект. для создания класса прописывается ключевое слово class ClassName

объект\ экземпляр\instance- конкретный дом(сущность которую создали по чертежу(классу))

атрибуты- характеристика обьекта. смао по себе переменная в классе

метод - действие. просто функция
"""



# order={
#     "id":1,
#     "customer":"Aibek",
#     "amount": 2500,
#     "status": 'new'
# }
# print(type(order))

# первый класс

class Order: # класс
    pass

order1=Order()
order2= Order()

print(type(order1))

print(order1==order2)  #false так как каждый обЪект разный и по отдельности сохраняются в разных ячейках памяти


#Конструктор __init__
#self -ссылка на обьект, попадает на первый параметр который прописан в методе __init__
class Order:
    def __init__(
        self ,
        
         order_id: int, 
         customer: str, 
         amount: int, 
         status: str
         ):


        self.order_id=order_id
        self.customer=customer
        self.amount= amount
        self.status=status

# order1=Order(order_id=1, customer='Aibek', amount=2500, status='new')
# order2=Order(2, 'Asan',3000, 'paid')


# print(order1.order_id)
# print(order1.status)
# order1.amount=4500
# print(order1.amount)


#можно добавить новый атрибут НО НЕЛЬЗЯ
# order1.product='морковь'
# print(order1.product)


# print(order1.customer_last_name)

# a=[1,2,3,4]
# b=[1,2,3,4]
# print(a==b)  # проверка значений

# print(a is b) # проверка ссылка


# a=5
# b=5
# print(a is b)

# a=[1,2,3,4]
# b=a.copy()
# print(a is b)


#методы

# class Order:
#     def __init__(
#         self ,
        
#          order_id: int, 
#          customer: str, 
#          amount: int, 
#          status: str
#          ):


#         self.order_id=order_id
#         self.customer=customer
#         self.amount= amount
#         self.status=status
#         self.discount=0
#         self.products=[]
    
#     def pay(self):
#         if self.status =='paid':
#             print('Дважды оплачивать нельзя')
#         else:
#             self.status='paid'

#     def info(self):
#         return {
#             'order_id': self.order_id,
#             'customer': self.customer,
#             "amount": self.amount,
#             'status': self.status,
#             'products': self.products
#         }

#     def apply_discount(self, procent):
#         if not 0 <= procent <=50:
#             raise ValueError("Скидка должна быть от 0 до 50")#вызов ошибки сами
#         self.discount=procent
#     def final_amount(self):
#         return self.amount-((self.amount * self.discount) /100)

#     def add_product(self, product_name, price, quantity ):{
#         self.products.append({
#             'product_name': product_name,
#             'price': price,
#             'quantity':quantity
#         })
#     }
# order1=Order(order_id=1, customer='Aibek', amount=2500, status='new')
# order2=Order(2, 'Asan',3000, 'paid')

# print(order1.info())

# order1.pay()
# print(order1.info())

# order1.pay()

# order1.apply_discount(10)

# print(order1.final_amount())

# print(order1.info())
# order1.add_product('хлеб', 35, 2)

# print(order1.info())
# order1.add_product('манты', 350, 4)
# print(order1.info())

# Создать класс BankAccount с атрибутами owner, card_number, balance =0
# добавить метод deposit - пополнить баланс (на 0 или < 0 нельзя)
#withdrow - снять (проверка есть деньги или нет)
# ментодд инфо owner, card_number, balance


class BankAccount:
    def __init__(
            self,
            owner: str,
            card_number: int,
            balance:int,
    ):
        self.owner = owner
        self.card_number = card_number
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            print('Сумма пополнения должна быть больше 0')
            return
        self.balance += amount
        print(f'Баланс пополнен на {amount}  баланс: {self.balance}')

    def withdrow(self, amount):
        if amount <= 0:
            print('Сумма снятия должна быть больше 0')
            return
        if amount > self.balance:
            print(f'Недостаточно средств. Баланс: {self.balance}')
            return
        self.balance -= amount
        print(f'Снято {amount}. Текущий баланс: {self.balance}')

    def info_b(self):
        return {
            'owner': self.owner,
            'card_number': self.card_number,
            'balance': self.balance,
        }


account1 = BankAccount('Naelya', 1234567813221, 400 )
print(account1.info_b())
account1.deposit(1000)
# account1.deposit(-50)
# account1.withdrow(300)
# account1.withdrow(5000)
print(account1.info_b())



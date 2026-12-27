"""Учебный проект «Интернет-магазин»."""
import json
from abc import ABC, abstractmethod
 
# ---------- исключения ----------

# ShopError, OutOfStockError, NotEnoughMoneyError
class ShopError(Exception):
    """Базовая ошибка интернет-магазина."""

class OutOfStockError(ShopError):
    """Товара на складе меньше, чем запрошено."""

class NotEnoughMoneyError(ShopError):
    """На балансе покупателя не хватает денег."""

# ---------- товары ----------
# Product, Food, Electronics, Clothing

class Product(ABC):
    """Абстрактный товар интернет-магазина."""
    def __init__(self, sku, name, price, stock=0):
        self.sku = sku
        self.name = name
        self.price = price
        self._stock = stock
    
    @property
    def price(self):
        return self._price
    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Цена должна быть больше 0")
        self._price = value
    
    @property
    def stock(self):
        """Остаток на складе (только чтение)."""
        return self._stock

    def restock(self, qty):
        """Увеличить остаток на складе."""
        if qty <= 0:
            raise ValueError("Количество должно быть больше 0")
        self._stock += qty
    
    def reduce(self, qty):
        """Уменьшить остаток на складе."""
        if qty > self._stock:
            raise OutOfStockError(
                f"{self.name}: на складе {self._stock}, запрошено {qty}"
            )
        self._stock -= qty
    
    def final_price(self):
        """Цена для покупателя."""
        return self.price
    
    @abstractmethod
    def category(self):
        """Название категории товара."""
    
    @abstractmethod
    def details(self):
        """Особенность товара одной строкой."""

    def __str__(self):
        return (
            f"[{self.sku}] {self.name} ({self.category()}, {self.details()})"
            f" — {self.final_price():.2f} сом, на складе: {self.stock}"
        )

class Food(Product):
    """Продукт питания со сроком годности."""
    def __init__(self,sku,name,price,stock=0, days_to_expire=0):
        super().__init__(sku, name, price, stock)
        self.days_to_expire = days_to_expire

    def category(self):
        return "Продукты"

    def details(self):
        return f"годен {self.days_to_expire} дн."

    def final_price(self):
        """Скидка 30%, если до конца срока 3 дня или меньше."""
        if self.days_to_expire <= 3:
           return round(self.price * 0.7, 2)
        else:
           return super().final_price()


class Electronics(Product):
    """Электроника с гарантией."""

    def __init__(self,sku,name,price,stock=0, warranty_months=0):
        super().__init__(sku, name, price, stock)
        self.warranty_months = warranty_months

    def category(self):
        return "Электроника"

    def details(self):
        return f"гарантия {self.warranty_months} мес."


class Clothing(Product):
    """Одежда определённого размера."""

    def __init__(self,sku,name,price,stock=0, size="M"):
        super().__init__(sku, name, price, stock)
        self.size = size
    
    def category(self):
        return "Одежда"
    
    def details(self):
        return f"размер {self.size}"


# ---------- скидки ----------
# Discount, NoDiscount, PercentDiscount, FixedDiscount
class Discount(ABC):
    """Абстрактная скидка."""
    @abstractmethod
    def apply(self, total):
        """Вернуть сумму после скидки."""
    
    @abstractmethod
    def describe(self):
        """Описание скидки строкой."""


class NoDiscount(Discount):
    """Отсутствие скидки."""
    def apply(self, total):
        return total

    def describe(self):
        return "без скидки"


class PercentDiscount(Discount):
    """Скидка в процентах от суммы."""
    def __init__(self, percent):
        if not 1 <= percent <= 50:
            raise ValueError("Процент скидки должен быть от 1 до 50")
        self.percent = percent

    def apply(self, total):
        return round(total * (1 - self.percent / 100), 2)

    def describe(self):
        return f"скидка {self.percent}%"


class FixedDiscount(Discount):
    """Скидка на фиксированную сумму в сомах."""
    def __init__(self, amount):
        if amount <= 0:
            raise ValueError("Сумма скидки должна быть больше 0")
        self.amount = amount
    
    def apply(self, total):
        return max(total - self.amount, 0)

    def describe(self):
        return f"скидка {self.amount} сом"

    
# ---------- покупатель ----------
# Customer
class Customer:
    """Покупатель магазина."""

    def __init__(self, name, email, balance=0):
        self.name = name.strip().capitalize()
        self.email = email
        self._balance = balance

    @property
    def email(self):
            return self._email

    @email.setter
    def email(self, value):
        value = value.strip().lower()
        if value.count("@") != 1:
            raise ValueError("Email должен содержать ровно один символ @")
        self._email = value

    @property   
    def balance(self):
       return self._balance
        
    def top_up(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть больше 0")
        self._balance += amount
        
    def pay(self, amount):
        if amount > self._balance:
            raise NotEnoughMoneyError(f"{self.name}: на балансе {self._balance}, нужно {amount}")
        self._balance -= amount

# ---------- корзина ----------
# Cart

class Cart:
    """Корзина покупателя."""

    def __init__(self):
        self._items = {}

    def add(self, product, qty=1):
        """Добавить товар; если уже есть — увеличить количество."""
        if qty <= 0:
            raise ValueError("Количество должно быть больше 0")
        in_cart = self._items[product.sku][1] if product.sku in self._items else 0
        if in_cart + qty > product.stock:
            raise OutOfStockError(
                f"{product.name}: на складе {product.stock}, "
                f"запрошено {in_cart + qty}"
            )
        if product.sku in self._items:
            self._items[product.sku][1] += qty
        else:
            self._items[product.sku] = [product, qty]

    def remove(self, sku):
        """Удалить товар из корзины."""
        if sku not in self._items:
            raise ShopError(f"Товара {sku} нет в корзине")
        del self._items[sku]

    def items(self):
        """Список позиций (product, qty)."""
        return [(product, qty) for product, qty in self._items.values()]

    def total(self):
        """Сумма корзины по final_price()."""
        return round(sum(p.final_price() * q for p, q in self.items()), 2)

    def is_empty(self):
        """True, если корзина пуста."""
        return not self._items

    def clear(self):
        """Очистить корзину."""
        self._items.clear()


# ---------- заказ ----------
# Order

class Order:
    """Оформленный заказ."""

    _next_id = 1

    def __init__(self, customer, items, total, discount):
        self.order_id = Order._next_id
        Order._next_id += 1
        self.customer = customer
        self.items = items
        self.total = total
        self.discount = discount

    def __str__(self):
        lines = [
            f"Заказ №{self.order_id}",
            f"Покупатель: {self.customer.name} ({self.customer.email})",
        ]
        for product, qty in self.items:
            lines.append(
                f"  {product.name} x{qty} = "
                f"{product.final_price() * qty:.2f} сом"
            )
        lines.append(f"Скидка: {self.discount.describe()}")
        lines.append(f"Итого: {self.total:.2f} сом")
        return "\n".join(lines)

# ---------- магазин ----------
# Shop

class Shop:
    """Интернет-магазин: каталог, заказы, оформление."""

    def __init__(self, name):
        self.name = name
        self._catalog = {}
        self.orders = []

    def add_product(self, product):
        """Добавить товар в каталог."""

        if product.sku in self._catalog:
            raise ShopError(f"Товар {product.sku} уже есть в каталоге")
        self._catalog[product.sku] = product

    def find(self, sku):
        """Найти товар по артикулу."""

        if sku not in self._catalog:
            raise ShopError(f"Товар {sku} не найден")
        return self._catalog[sku]
    
    def show_catalog(self, category=None):
        """Напечатать все товары или товары одной категории."""
        print(f"=== Каталог: {self.name} ===")
        for product in self._catalog.values():
            if category is None or product.category() == category:
                print(product)

    def checkout(self, customer, cart, discount=None):
        """Оформить заказ."""
        if cart.is_empty():                              # 1
            raise ShopError("Корзина пуста")
        if discount is None:                             # 2
            discount = NoDiscount()
        for product, qty in cart.items():                # 3
            if qty > product.stock:
                raise OutOfStockError(
                    f"{product.name}: на складе {product.stock}, нужно {qty}"
                )
        total = discount.apply(cart.total())             # 4
        customer.pay(total)                              # 5
        for product, qty in cart.items():                # 6
            product.reduce(qty)
        order = Order(customer, cart.items(), total, discount)  # 7
        self.orders.append(order)
        cart.clear()
        return order

    def save_orders(self, path):
        """Сохранить заказы в JSON-файл."""
        data = []
        for order in self.orders:
            data.append({
              "order_id": order.order_id,
                "customer": order.customer.name,
                "items": [
                    {"sku": p.sku, "name": p.name, "qty": q,
                     "price": p.final_price()}
                    for p, q in order.items
                ],
                "total": order.total,  
            })
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    def report(self):
        """Количество заказов и общая выручка."""
        revenue = sum(order.total for order in self.orders)
        print(f"Заказов: {len(self.orders)}, выручка: {revenue:.2f} сом")


 
if __name__ == "__main__":
    # сценарий проверки из раздела 5
    # --- 1. Магазин и каталог ---
    shop = Shop("Ала-Тоо Маркет")
    shop.add_product(Food("F1", "Молоко", 95, 20, days_to_expire=2))
    shop.add_product(Food("F2", "Сыр", 450, 10, days_to_expire=14))
    shop.add_product(Electronics("E1", "Наушники", 2500, 5, warranty_months=12))
    shop.add_product(Electronics("E2", "Ноутбук", 45000, 2, warranty_months=24))
    shop.add_product(Clothing("C1", "Футболка", 800, 30, size="M"))
    shop.add_product(Clothing("C2", "Куртка", 5200, 3, size="L"))

    shop.show_catalog()
    print()
    shop.show_catalog("Электроника")

    # --- 2. Проверка ошибок ---
    print("\n--- Проверка ошибок ---")
    try:
        Product("X1", "Тест", 100)
    except TypeError as e:
        print("Абстракция:", e)

    try:
        shop.add_product(Food("F1", "Кефир", 80, 5, days_to_expire=5))
    except ShopError as e:
        print("Ошибка:", e)

    try:
        shop.find("Z9")
    except ShopError as e:
        print("Ошибка:", e)

    milk = shop.find("F1")
    try:
        milk.price = -10
    except ValueError as e:
        print("Ошибка:", e)

    try:
        milk.stock = 100
    except AttributeError:
        print("Ошибка: stock только для чтения")

    try:
        Customer("Тест", "test.mail.kg")
    except ValueError as e:
        print("Ошибка:", e)

    try:
        PercentDiscount(70)
    except ValueError as e:
        print("Ошибка:", e)

    # --- 3. Покупатель и корзина ---
    print("\n--- Покупка ---")
    aibek = Customer("  aIBEK ", "  AIBEK@Mail.KG ", 10000)
    print(f"Покупатель: {aibek.name}, {aibek.email}, баланс {aibek.balance}")

    cart = Cart()
    cart.add(shop.find("F1"), 2)
    cart.add(shop.find("E1"))
    cart.add(shop.find("C1"), 3)
    cart.add(shop.find("F1"), 1)  # повторно: количество станет 3

    try:
        cart.add(shop.find("E2"), 5)
    except OutOfStockError as e:
        print("Ошибка:", e)

    print("Сумма корзины:", cart.total())

    order = shop.checkout(aibek, cart, PercentDiscount(10))
    print(order)
    print("Баланс после покупки:", aibek.balance)
    print("Остаток молока:", shop.find("F1").stock)

    # --- 4. Не хватает денег ---
    print("\n--- Не хватает денег ---")
    cart.add(shop.find("E2"))
    try:
        shop.checkout(aibek, cart)
    except NotEnoughMoneyError as e:
        print("Ошибка:", e)
    print("Баланс не изменился:", aibek.balance)
    print("Остаток ноутбуков не изменился:", shop.find("E2").stock)

    # --- 5. Пополнение и второй заказ ---
    aibek.top_up(50000)
    order2 = shop.checkout(aibek, cart, FixedDiscount(2000))
    print(order2)

    # --- 6. Пустая корзина ---
    try:
        shop.checkout(aibek, cart)
    except ShopError as e:
        print("Ошибка:", e)

    # --- 7. Отчёт ---
    print()
    shop.report()

        # --- Остальные методы ---
    print("\n--- Остальные методы ---")
    laptop = shop.find("E2")
    laptop.restock(3)
    print("Ноутбуков после поставки:", laptop.stock)
    try:
        laptop.restock(0)
    except ValueError as e:
        print("Ошибка:", e)

    cart.add(shop.find("F2"))
    cart.remove("F2")
    print("Корзина пуста после remove:", cart.is_empty())
    try:
        cart.remove("F2")
    except ShopError as e:
        print("Ошибка:", e)

    try:
        aibek.top_up(-100)
    except ValueError as e:
        print("Ошибка:", e)

    print("FixedDiscount(1000) к сумме 500:", FixedDiscount(1000).apply(500))
    print("NoDiscount:", NoDiscount().describe())

shop.save_orders("orders.json")
print("Заказы сохранены в orders.json")

    

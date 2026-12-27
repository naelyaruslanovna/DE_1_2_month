from abc import ABC, abstractmethod

class Validator(ABC):

    message='incoorect msg'
    
    def is_valid(self, value):
        pass


class NotEmpty(Validator):
    message= 'Not Empty value'
    def is_valid(self, value):
        return (value).strip() !=""
    
class IsNumber(Validator):
    message= 'value must be number'
    def is_valid(self, value):
        try:
            float(value)
            return True
        except ValueError:
            return False

class InRange(Validator):
    def __int__(self, min_value, max_value):
        self.min_value=min_value
        self.max_value=max_value
        self.message= f"value must be from {min_value} to {max_value}"
    
    def is_valid(self,value):
        try:
            return self.min_value<= float(value) <= self.max_value
        except ValueError:
            return False

class IsEmail(Validator):
    message='incorrect email'

    def is_valid(self,value):
        value=str(value)
        return value.count("@")==1 and '.' in value.split('@')[1]

class Column:
    def __init__(self, name, validators):
        self.name=name
        self.validators=validators
    def check(self, value):
        errors=[]
        for i, value in enumerate(value):
            for validator in self.validators:
                if not validator.is_valid(value):
                    errors.append(f"{self.name} {[i]}  message: {validator.message}")
                    break
        return errors

class Table:
    def __init__(self, column):
        self.column=column
    
    def validate(self, rows):
        errors=[]
        for column in self.column:
            values=[row.get(column.name, "") for row in rows]
            errors.extend(column.check(values))
        return errors

table=Table(
    [
        Column("id", [IsNumber(), NotEmpty()]),
        Column("email", [IsEmail(), NotEmpty()]),
        Column("amount", [IsNumber(), InRange(0, 1000000)])
    ]
    
)
rows = [
    {"id": "1", "email": "a@mail.kg", "amount": "2500"},
    {"id": "", "email": "bad-email", "amount": "abc"},
    {"id": "3", "email": "c@mail.kg", "amount": "-50"},
]

for error in table.validate(rows):
    print(error)
# Задача 2. Студент и оценки ★
# Создайте класс Student с атрибутами name и grades (пустой список).

# •	Имя при создании очищается от пробелов и приводится к виду "Aibek".
# •	Метод add_grade(grade) добавляет оценку. Если оценка не от 1 до 5
# — ValueError("Оценка должна быть от 1 до 5").
# •	Метод average() возвращает средний балл с округлением до 2 знаков (0, если оценок нет).
# •	Метод __str__ возвращает строку как в примере ниже.
# Ожидаемый вывод:
# Aibek: средний балл 4.67 (3 оценки)


class Student:  
    def __init__(self, name: str):
        self.name = name.strip().capitalize()  # strip() убирает пробелы по краям, capitalize() делает "Aibek"
        self.grades = []

    def add_grade(self, grade: int):  # метод для добавления одной оценки
        try:  # пробуем добавить оценку
            if not 1 <= grade <= 5:  # оценка вне диапазона 1–5
                raise ValueError("Оценка должна быть от 1 до 5")  # выбрасываем ошибку
            self.grades.append(grade)  # оценка правильная — добавляем
        except ValueError as e:  # ловим ошибку прямо здесь
            print(e)  # выводим текст ошибки

    def average(self):
        if not self.grades:
            return 0 
        return round(sum(self.grades) / len(self.grades), 2)  # сумма / количество, округляем до 2 знаков

    def __str__(self):  # специальный метод: определяет, что выведет print(объект)
        return f"{self.name}: средний балл {self.average()} ({len(self.grades)} оценки)"  # собираем строку через f-строку


s = Student("  aIBEK  ")  # создаём студента; имя с пробелами и «кривым» регистром специально для проверки
s.add_grade(5) 
s.add_grade(4)  
s.add_grade(5)  
print(s)  



# Задача 4. Товар 
# Создайте класс Product с атрибутами name, price, quantity (по умолчанию 0).
# •	Метод total_value() возвращает стоимость всего остатка (цена × количество).
# •	Метод restock(n) увеличивает количество на n.
# •	Метод sell(n) уменьшает количество; если товара не хватает — ValueError.
# •	Метод __str__ возвращает строку вида "Ноутбук: 3 шт. по 55,000 сом".

class Product:
    def __init__(self, name:str, price: int, quantity: int=0):
        self.name=name
        self.price=price
        self.quantity=quantity
    
    def total_value(self):
        return self.price*self.quantity

    def restock(self,n:int):
        self.quantity+=n

    def sell(self, n:int):
        if n > self.quantity:
            raise ValueError(f"Недостаточно товара: в наличии {self.quantity}, запрошено {n}")
        self.quantity -= n

    def __str__(self):
        return f"{self.name}: {self.quantity} шт. по {self.price} сом"
p = Product("Ноутбук", 55000, 3)
print(p)               
print(p.total_value()) 

p.restock(2)
print(p) 

p.sell(3)   
print(p)         

# Задача 6. Корзина покупок ★★
# Создайте класс Cart.
# •	Атрибут items — словарь {название: {"price": цена, "qty": количество}}.
# •	Метод add(name, price, qty=1) — если товар уже есть, увеличивает количество.
# •	Метод remove(name) — удаляет товар; если его нет — KeyError с понятным сообщением.
# •	Методы total() — сумма корзины, count() — общее количество единиц товара.
# •	Метод apply_discount(percent) — сохраняет скидку; total() должен её учитывать.

class Cart:
    def __init__(self):
        self.items={}
        self.discount=0

    def add(self, name: str, price: float, qty: int = 1):
        if name in self.items:
            self.items[name]["qty"] +=qty
        else:
            self.items[name]={"price": price, "qty": qty}
    def remove(self, name:str):
        if name not in self.items:
            raise KeyError(f"Товара '{name}' нет в корзине")
        del self.items[name]

    def count(self):
        return sum(item["qty"] for item in self.items.values())

    def apply_discount(self, percent:float):
        if not 0 <=percent <=100:
            raise ValueError("Скидка должна быть от 0 до 100%")
        self.discount=percent

    def total(self) -> float:
        subtotal = sum(i["price"] * i["qty"] for i in self.items.values())
        return subtotal * (1 - self.discount / 100)

cart = Cart()
cart.add("Ноутбук", 55000)
cart.add("Мышь", 1000, 2)
cart.add("Мышь", 1000)       # теперь мышей 3
print(cart.count())          # 4
print(cart.total())          # 58000.0
cart.apply_discount(10)
print(cart.total())          # 52200.0
# cart.remove("Мышь")
# cart.remove("Клавиатура")    

# Создайте класс Temperature(celsius).
# •	Свойство celsius с сеттером: значение ниже −273.15 вызывает ValueError.
# •	Вычисляемые свойства fahrenheit (C × 9/5 + 32) и kelvin (C + 273.15).
# •	Сеттер для fahrenheit: при записи в Фаренгейтах пересчитывает и сохраняет значение в Цельсиях.

class Temperature:
    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius: float):
        self.celsius = celsius  # проходит через сеттер, значит проверка срабатывает и тут

    @property  # превращает метод в атрибут
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        if value < self.ABSOLUTE_ZERO:
            raise ValueError(f"Температура не может быть ниже {self.ABSOLUTE_ZERO} °C")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        self.celsius = (value - 32) * 5 / 9  # пересчёт в Цельсии + проверка через сеттер celsius

    @property
    def kelvin(self):
        return self._celsius + 273.15


t = Temperature(25)
print(t.celsius, t.fahrenheit, t.kelvin)  # 25 77.0 298.15
t.fahrenheit = 212
print(t.celsius)                          # 100.0
try:
    t.celsius = -300
except ValueError as e:
    print(e)                              # Температура не может быть ниже -273.15 °C


# Задача 12. Сотрудники ★★
# Создайте класс Employee(name, salary) с методами annual_salary() (зарплата × 12) и info().
# •	Developer(name, salary, language) — info() дополняет результат родителя языком (super()).
# •	Manager(name, salary, bonus) — annual_salary() = результат родителя + годовой бонус.
# •	Intern(name, salary, months) — annual_salary() считает только за months месяцев.
# •	Посчитайте общий годовой фонд оплаты для списка из 5 сотрудников разных классов.


# Шаг 1. Базовый класс: общее для ВСЕХ сотрудников
class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary  # зарплата в месяц

    def annual_salary(self):
        return self.salary * 12  # обычный сотрудник получает 12 месяцев

    def info(self):
        return f"{self.name}: {self.salary} сом/мес"


# Шаг 2. Developer — дополняет info() родителя
class Developer(Employee):
    def __init__(self, name: str, salary: float, language: str):
        super().__init__(name, salary)  # name и salary сохраняет родитель
        self.language = language        # своё новое поле

    def info(self):
        return f"{super().info()}, язык: {self.language}"  # берём строку родителя и дописываем


# Шаг 3. Manager — дополняет annual_salary() родителя
class Manager(Employee):
    def __init__(self, name: str, salary: float, bonus: float):
        super().__init__(name, salary)
        self.bonus = bonus  # годовой бонус

    def annual_salary(self):
        return super().annual_salary() + self.bonus  # salary * 12 + бонус


# Шаг 4. Intern — полностью заменяет annual_salary()
class Intern(Employee):
    def __init__(self, name: str, salary: float, months: int):
        super().__init__(name, salary)
        self.months = months  # сколько месяцев длится стажировка

    def annual_salary(self):
        return self.salary * self.months  # не 12, а только months


# Шаг 5. Список из 5 сотрудников разных классов и общий фонд
staff = [
    Employee("Айгуль", 40000),
    Developer("Бекзат", 90000, "Python"),
    Developer("Нурлан", 80000, "JavaScript"),
    Manager("Эльмира", 100000, 200000),
    Intern("Тимур", 20000, 3),
]

for emp in staff:
    print(f"{emp.info()} -> за год {emp.annual_salary()} сом")

total = sum(emp.annual_salary() for emp in staff)  # полиморфизм: у каждого своя annual_salary()
print(f"Общий годовой фонд: {total} сом")





# Задача 18. Уведомления ★★
# Создайте абстрактный класс Notifier с абстрактным методом send(message).
# •	ConsoleNotifier — печатает [CONSOLE] сообщение.
# •	FileNotifier(path) — дописывает сообщение с датой и временем в файл.
# •	TelegramNotifier(chat) — печатает [TELEGRAM @chat] сообщение (имитация).
# •	Функция alert_all(notifiers, message) отправляет сообщение через все уведомители.
# •	Добавьте в базовый класс счётчик отправленных сообщений, общий для всех наследников.

from abc import ABC, abstractmethod
from datetime import datetime


# Шаг 1. Абстрактный базовый класс с общим счётчиком
class Notifier(ABC):
    sent_count = 0  # атрибут КЛАССА: один на всех, а не у каждого объекта свой

    @abstractmethod
    def send(self, message: str):
        # Общая часть для всех наследников: увеличить счётчик.
        # Пишем Notifier.sent_count, а не self.sent_count,
        # иначе у объекта появится свой отдельный атрибут и общий счётчик не изменится.
        Notifier.sent_count += 1


# Шаг 2. Наследники: каждый реализует send() по-своему и вызывает super().send()
class ConsoleNotifier(Notifier):
    def send(self, message: str):
        print(f"[CONSOLE] {message}")
        super().send(message)  # +1 к общему счётчику


class FileNotifier(Notifier):
    def __init__(self, path: str):
        self.path = path

    def send(self, message: str):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.path, "a", encoding="utf-8") as f:  # "a" — дописать в конец файла
            f.write(f"{now} {message}\n")
        super().send(message)


class TelegramNotifier(Notifier):
    def __init__(self, chat: str):
        self.chat = chat

    def send(self, message: str):
        print(f"[TELEGRAM @{self.chat}] {message}")
        super().send(message)

# Шаг 3. Функция, которой всё равно, какие именно уведомители ей дали
def alert_all(notifiers, message: str):
    for n in notifiers:
        n.send(message)  # полиморфизм: у каждого свой send()


# Шаг 4. Проверка
notifiers = [
    ConsoleNotifier(),
    FileNotifier("notifications.log"),
    TelegramNotifier("aibek"),
]

alert_all(notifiers, "Сервер перезагружен")
alert_all(notifiers, "Бэкап завершён")
print(f"Всего отправлено: {Notifier.sent_count}")  # 6

try:
    Notifier()  # нельзя создать объект абстрактного класса
except TypeError as e:
    print("Ошибка:", e)


# Задача 10. Конфигурация пайплайна ★★★
# Создайте класс PipelineConfig. Разрешённые ключи хранятся в атрибуте класса
# ALLOWED = {"source", "target", "batch_size", "retries"}, а настройки — в защищённом словаре _settings.
# •	Метод set(key, value) — если ключ не разрешён, KeyError; batch_size и retries должны быть положительными целыми.
# •	Метод get(key, default=None).
# •	Свойство keys — отсортированный список заданных ключей (только чтение).
# •	Метод is_complete() — True, если заданы все разрешённые ключи.


class PipelineConfig:  # объявляем класс конфигурации пайплайна
    # Шаг 1. Атрибуты класса: правила общие для всех конфигураций
    ALLOWED = {"source", "target", "batch_size", "retries"}  # множество разрешённых ключей (одно на весь класс)
    POSITIVE_INT_KEYS = {"batch_size", "retries"}  # ключи, значения которых должны быть положительными целыми

    def __init__(self):  # конструктор: вызывается при создании объекта PipelineConfig()
        self._settings = {}  # пустой словарь настроек; "_" — защищённый, снаружи напрямую не трогаем

    # Шаг 2. set() с проверками
    def set(self, key: str, value):  # метод записи одной настройки
        if key not in self.ALLOWED:  # если ключа нет среди разрешённых...
            raise KeyError(f"Недопустимый ключ '{key}'. Разрешены: {sorted(self.ALLOWED)}")  # ...выбрасываем KeyError
        if key in self.POSITIVE_INT_KEYS:  # если это batch_size или retries — нужна доп. проверка значения
            # bool — подкласс int (True == 1), поэтому исключаем его отдельно
            if not isinstance(value, int) or isinstance(value, bool) or value <= 0:  # не int, или bool, или <= 0
                raise ValueError(f"'{key}' должен быть положительным целым числом, получено {value!r}")  # ошибка значения; !r показывает repr ('3' в кавычках)
        self._settings[key] = value  # все проверки пройдены — сохраняем значение в словарь

    # Шаг 3. get() как у словаря
    def get(self, key: str, default=None):  # метод чтения настройки; default — что вернуть, если ключа нет
        return self._settings.get(key, default)  # dict.get не падает с ошибкой, а возвращает default

    # Шаг 4. Свойство только для чтения (сеттера нет)
    @property  # декоратор: метод keys будет вызываться как атрибут, без скобок
    def keys(self):  # геттер свойства keys
        return sorted(self._settings)  # sorted по словарю даёт новый отсортированный список его ключей

    # Шаг 5. Все ли разрешённые ключи заданы
    def is_complete(self):  # проверка полноты конфигурации
        return self.ALLOWED <= self._settings.keys()  # <= для множеств: «ALLOWED — подмножество заданных ключей»


cfg = PipelineConfig()  # создаём пустую конфигурацию
cfg.set("source", "postgres://db")  # задаём источник
cfg.set("batch_size", 500)  # задаём размер пачки (положительное целое — проходит проверку)
print(cfg.keys)                     # ['batch_size', 'source'] — свойство, поэтому без скобок
print(cfg.get("target", "не задан"))  # не задан — target ещё нет, возвращается default
print(cfg.is_complete())            # False — заданы не все 4 ключа

cfg.set("target", "s3://bucket")  # задаём приёмник
cfg.set("retries", 3)  # задаём число повторов
print(cfg.is_complete())            # True — теперь заданы все разрешённые ключи

for key, value in [("timeout", 30), ("batch_size", -5), ("retries", "3")]:  # три заведомо неправильные пары
    try:  # пробуем записать
        cfg.set(key, value)  # здесь будет выброшено исключение
    except (KeyError, ValueError) as e:  # ловим любую из двух ошибок
        print(type(e).__name__, e)  # печатаем имя класса ошибки и её текст

try:  # пробуем записать в свойство только для чтения
    cfg.keys = ["hack"]  # у keys нет сеттера — Python не даст присвоить
except AttributeError as e:  # ловим ошибку «нет сеттера»
    print("AttributeError:", e)  # печатаем её

#============= Функция =============
"""
Функция - именованный блок кода, который выполняет определенную задачу
Don`t repeat yourself - не повторяйся
структура:
def <название функции>(параметры):
    <тело функции>
    return <что должен вернуть> / если return не приписывается то ответ будет None
<название функции>(аргументы)
"""

def hello():
    print("Hello")
hello()

def sum(num1: int, num2:int ):
    return num1 + num2
print(sum(num1=2, num2=3))

"""
Параметры настройки которые передаются при создании функции
виды параметров
обязательные
не обязательные

2.1 дефолтные
2.2 *args
2.3    **kwargs

Аргументы значение которое мы передаем когда вызываем саму функцию
именованные
позиционные

Правило когда передается аргументы при вызове функции нужно передать сначала 
позиционные фргументы и только после этого именованые

"""

def sum(num1: int, num2:int ):
    return num1 + num2
print(sum(num1=2, num2=3))
print(sum(2,4))


# Необязательные
# дефолтные
def sum(num1: int, num2:int = 4, num3:int =2, num4:int =2, ):
    return num1 + num2 + num3 + num4

print(sum(2, num3=3, num4=6))


# *args - попадает все лишние позиционные аргументы кортеж

def print_numbers(a,b,*args):
    print("a",a)
    print("b",b)
    print("*args",args)

print_numbers(3,4,5,6,7,8,9,10)

# kwargs попадают все лишние именованные аргументы dict
def test(a,b,c, **kwargs):
    print('a', a)
    print('b', b)
    print('c', c)
    print('kwargs', kwargs)

test(a=1, b=2, c=3, d=4,e=5, j=6)


# ================================
"""
Создать функцию которая принимает возраст и если в > 18 то return проходите  или возраст не подходит
"""

def check_age(age:int) -> str:
    if age >=18:
        return "Проходит"
    return "Не проходите"

validation_result = check_age(20)
print(validation_result)

if validation_result == "Не проходите":
    print("end")


#============Модули, пакеты библиотека============

"""
Модуль файл формата .py
Пакет(библиотека) это папка с модулями и также имеет файл __init__.py
"""

# Структура кода или проекта
import math
# from math import sqrt  # в самом начале

SOURSE_FILE = 'lesson6' # константы

# ваши функции

# создать функцию about_me которая должна выводить имя возраст город и любимое занятие в виде словаря

def about_me():
    name = input("Enter your name")
    age = int(input("Enter your age"))
    city = input("Enter your city")
    hobbies = input("Enter your hobbies").split(',')
    return {
        "name": name,
        "age": age,
        "city":city,
        "hobbies": hobbies
    }

print(about_me())



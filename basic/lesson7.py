#======== Область видимости ===========
"""
Область видимости(scope) - эта часть программы в которой переменная видна, то есть к ней можно обратиться

ПРимер из жизни
затонированная машина изнутримы видим что происходит снаружи, но а  снаружи не видем что происходит внутри 

LEGB
L- local - внутри текущей функции
E - enclosing - внутри внешней функции если функция вложенная
G - global - на уровне файла(модуля)
B- build-in - Имена python(len, print, sum)
"""

str_gl = 'global' # G

def func():
    str1 = "local"
    print(str1, str_gl)

func()


def func1():
    a = 'hello'  # E
    def func2():
        b= 'world' # L

total = 100
def add(num):
    global total
    total = total + num
    num2 = 4
    def add2(num3):
        nonlocal num2
        num2 = num2 + num3
        return num2
    print(add2(4))

    return total
print(add(10))

# ================ Декораторы =================

"""
Функция высшего порядка - функция которая принимает аргументом другую функцию
функцию, создает внутри себя функцию, вызывать, возвращать
Декораторы - функция высшего порядка, которая нужна чтобы расширить функцию но при этом не меняя ее функционал
это просто функция обертка
"""

from datetime import datetime

def decorator1(func):
    def wrapper(*args, **kwargs):
        print('start', datetime.now())
        func(*args, **kwargs)
        print('finish', datetime.now())
    return wrapper

# @decorator1
def bye():
    print("bye bye")

decorator1(bye())


def outer_decarator(num):
    def inner_decarator(func):
        def wrapper(*args, **kwargs):
            for i in range(num):
                func(*args, **kwargs)
        return wrapper
    return inner_decarator


@outer_decarator(5)
def hello():
    print("Hello world")


hello()


def limit_calls(max_calls):
    def decorator(func):
        calls = 1
        def wrapper(*args, **kwargs):
            nonlocal calls
            calls += 1
            if calls > max_calls:
                print("limit up")
                return
            return func(*args, **kwargs)
        return wrapper
    return decorator

@limit_calls(3)
def test():
    print("testing ............")


test()
test()

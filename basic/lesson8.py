#========== try\ except  Ошибки и обработка исключений========
"""
1 ошибка- со стороны програмиста
2 исключение - со стороны клиента пользователя

"""
#исключение можно обработать

#ошибка- нельзя обработать
# def a()
#     return "hello"

"""виды ошибок

1 синтаксическая ошибка-когда код написан неправильно
# def a() по синтаксису тут должна быть :

2 ошибка выполнения Runtime Error
Код прописан правильно, но возникает проблема самого выполения

# print(5/0)
3 Логические ошибки
программа работает но выдает неправильный результат

Проверить переменную num меньше 20

# num=20
# if num <20:
#     print(True)
# else:
#     print(False)
Ожидалось проверка на меньше, но вписали проверку на меньше или равно из-за чего произошла логическая ошибка
"""

# if 5==4:
#     print("hi")
# else:
#     print("hello")


# виды исключений
#Все ошибки которые мы можем обработать считаются исключениями
#Value error- это ошибка ввода/ Несоответствие типов данных

# age = int("hello")

# ZeroDivisionError - при попытке делить на ноль
# print(5/0)

# NameError - когда такой переменной или названия нет в файле либо в области видимости

# print(name)

# def func():
#     num1=34

# result=num1+num

# def a():
#     c=3

# def b():
#     result=c+4

#IndexError - индекса нет такого
# num_list=[1,2,3]
# print(num_list[0])

#KeyError- когда ключа нет в словаре
# student={
#     "name": 'Naelya',
#     "age":21
# }
# print(student.get('last_name'))


# Практика

#==========Обработка исключений=========

# Конструкция try\ except

"""обработчик ошибок(исключений)

Структура:

try:
<что он должен попытаться сделать>

учсузе <исключение которое ожидаем>  \<ничего не прописать>:
<что делать если поймал исключение>
"""

# try:
#     age=int(input("Enter age"))
#     print(age)

#     if age >18:
#         print("Goo")
# except ValueError as exp:
#     print("Нужно вводить число", exp)

# try:
#     num_list=[1,2,3,4,5]

#     user_index=int(input("Enter index"))
#     print(num_list[user_index])
# except IndexError:
#     print('Такого индекса нет')
# except ValueError:
#     print('Индекс должен быть числом')

# try:
#     num_list=[1,2,3,4,5]

#     user_index=int(input("Enter index"))
#     print(num_list[user_index])
# except Exception as exp:
#     print(exp)

# print("hello")


# Написать программу деления 2х чисел и обработать исключение ZeroDivisionError

# try:
#     n1=int(input("Enter n1"))
#     n2=int(input("Enter n2"))
#     print(n1/n2)
# except ZeroDivisionError:
#     print("Без нуля")
# except ValueError:
#     print("value")


#else finally

# try:
#     age=int(input("Enter age"))
#     print(age)

# except ValueError as exp:
#     print("Нужно вводить число", exp)
# else:
#     if age >18:
#         print("Goo")


#finally работает в любом случае

# try:
#     age=int(input("Enter age"))
#     print(age)

# except ValueError as exp:
#     print("Нужно вводить число", exp)
# else:
#     if age >18:
#         print("Goo")
# finally:
#     print("Программа закрыта")


# def a():
#     try:
#         return 0
#     finally:
#         return 1
# print(a())




for i in range(3):

    print(i)
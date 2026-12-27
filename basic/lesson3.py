# ==========Списки==========
"""
Набор элементов 
Свойства:
Изменяемый
Упорядоченный
Итерируемый
Индексируемый
"""

# Литералы []
zakup = ["морковь", 'колбаса', 1,2,True, False]
print(zakup)

lst1 = list('abc')
print(lst1)

# lst2 = list(122)
# print(lst2)

empty = []
print(empty)

empty1 = list()
print(empty1)

# индексы и срезы
sales = [1200, 850, 3400, 2500]
print(sales[0])
print(sales[-1])
print(sales[:2])
print(sales[-3:])
print(sales[1::2])
print(sales[::-1])

sales[1] = 1850
print(sales)

#методы списков
# добавление

lst1 = ['морковь', 'колбаса', 'сыр', "горох"]
lst1.append("майонез")
print(lst1)

lst1.insert(1, 'соленые огурцы')
print(lst1)

lst2 = ['яйцо', 'свелка']

lst1.extend(lst2)
print(lst1)

# удаление
lst1.remove('свелка')
print(lst1)

deleted_product = lst1.pop(-2)
print(deleted_product)

sales = [1200, 850, 3400, 2500]

sales.sort(reverse=True)
print(sales)

lst1.sort()
print(lst1)

lst1.append(['колбаса', 'сыр'])
print(lst1)

table1 = [
    ['id', 'name', 'city'],
    ['1', 'Asan', 'Bishkek'],
    ['2', 'Asyl', 'Osh']
]
print(table1[0])
print(table1[1][1])
print(table1[2][2])

a = [1,2,3,4,5]
b = a.copy()
a.append(6)

print(b)
print(a)

a = [1,2,3,4,5]
b = [1,2,3,4,5]
print(id(a))
print(id(b))

# Кортежи
"""
неизменяемый
индексируемый
итерируемый
упорядоченный

"""

# Литералы 

a = 1,2,3,4
print(type(a))

b = (5)
print(type(b))

tpl1 = (1,2,3,4,5, ['hi', 'h1'])
tpl1[-1].append('hello')
print(tpl1)
print(tpl1[:2])

a, b, c = 1, 2, 3
print(a)
print(b)
print(c)

#========== Словари=================
"""
Словарь - коллекция ключей и значений
Литералы dict {key: value}, {}
key - неизменяемые типы данных могут быть ячейка памяти не меняется
value - любые типы данных
Свойство
изменяемый
неиндексируемый
лже уропядоченный (упорядоченный)
итерируемый
"""

user_info = {
    "id": 101,
    "name": "Aibek",
    "city": "Bishkek",
    "is_active": True,
    # None: None # можно так
}

print(user_info)
print(user_info['city'])
# print(user_info['last_name'])
print(len(user_info))

print(user_info.get("last_name", 'Not'))
print(user_info.get("last_name", 'Not'))

user_info['city'] = 'Naryn'
print(user_info)
user_info['last_name'] = 'Asanbekov'
print(user_info)
user_info.update({'age': 25, 'city': "Bishkek"})
print(user_info)

print(user_info.values()) #список значений
print(user_info.keys())  #список ключей
print(user_info.items())   #список кортежей парами(ключ значение)

print(sorted(user_info))


response = {
    'status': 200,
    "count": 2,
    "data":[
        {
            "id":1,
            "name": "Asan",
            "address":{
                'city': 'Bishkek',
                'street': 'Manas',
                'home':104
            }
        },
        {
                    "id":2,
                    "name": "Aktan",
                    "address":{
                        'city': 'Naryn',
                        'street': 'Atbashy',
                        'home':105
                    }
        }
    ]
}

print(response['status'])
print(response['data'][0]['address']['street'])

#========== Множества =================

"""
Коллекция данных как и списки и кортежи
Свойтсва
Изменяемый
Ключи, Неиндексируемый
Итерируемый
Неупорядоченный
Уникальный
Литералы {key, key}
"""

a = {1,2,3,1,2,3,4,5}
print(a)

empty = set()
print(empty)
print(type(empty))

ids = {1001, 1002, 1003, 1004, 2005}
ids.add(1010)
ids.add(2003)
ids.add(1015)
ids.add(1014)

print(ids)
ids.remove(1002)
print(ids)
ids.discard(1035)

ids1 = {1001, 1002, 1003, 1001,1004, 2005}
ids2 = {1001, 1002, 1005, 1013, 1014,2015}
# Объединение
print(ids1 | ids2)
print(ids1.union(ids2))

#Пересечение
print(ids1 & ids2)
print(ids1.intersection(ids2))

#Разность
print(ids1 - ids2)
print(ids2 - ids1)
print(ids1.difference(ids2))

# Симетричная разность
print(ids1^ids2)
print(ids1.symmetric_difference(ids2))

print(ids1 - ids2 | ids2 - ids1)

# usd = float(input("Введите сумму: "))
# result = usd * 87.45
# print(result)

day_rows = 3750000
one_rows_weight = 512
one_day_bytes = day_rows * one_rows_weight
total = one_day_bytes * 30
gb = round(total/1024*3, 2)
print(gb)

#========== Строки

"""
ПОследоввательность символов
свойства
незменяемый
упорядоченный
итерируемый
индексируемый
"""

# Литералы строк '' ""

city = 'Bishkek'
name = "Asan"
text = """
Hello How are u
"""
text2 = '''
hello
world
'''

# print(text)
# print(text2)

text = "it's"
text3 = 'capital "Bishkek"'

number = str(1500)

# Экранизация

# \n перенос строки

print("hello \n world")

#\t табуляция
print("hello \t world")

#\\
print("https:\\table")

#\ ковычки
print('it\'s')

# Операция со строками
# КОнкатенация
text1 = 'hello'
text2 = 'world'
result = text1 + " " + text2
print(result)

print("Hello " * 30)

# Длина
print(len("Data engineering"))
print('r' in "Data engineering")
print('w' in "Data engineering")

#Сравнение

print('abc' == 'abc')
print('aBc' == 'abc')

# индексы
text = 'hello world, my name is Asan. How are you?'
#01234
#-5-4-3-2-1-0
print(text[0])
print(text[4])

print(text[-1])
# Срезы
print(text[0:5])
print(text[:5])

print(text[6:])
print(text[6:-1])

# step
print(text[::2])
print(text[::-1])

# Пример DE
date = '2026-11-25'
year = date[:4]
print(year)

day = date[-2:]
print(day)

month = date[5:7]
print(month)

#25.11.2026
print(day + "."+month+ "." +year)

#date[:4] = "2027" так нельзя так как строка не изменяемый тип данных

date1 = "2027" + date[4:]
print(date1)

# методы

name = 'my name is Naelya  '
print(name.lower())
print(name.upper())
print(name.title())
print(name.capitalize())
print(name.rstrip("*"))
print(name.lstrip("*"))
print(name.strip())
print(name.find('n'))
print(name.replace("*", "-",2))





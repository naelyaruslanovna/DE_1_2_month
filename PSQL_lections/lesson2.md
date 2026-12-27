# =========== работа с БД ==============
# CREATE
# ALTER
# INSERT
# SELECT
# UPDATE
# DELETE

# создание бд через терминал
CREATE DATABASE <db_name>;

# создание таблиц
CREATE TABLE <table_name>(
    <column_name1><type(ограничение)>,
    <column_name2><type(ограничение)>,
    <column_name3><type(ограничение)>
)

# Пример
CREATE TABLE teachers(
    teacher_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    specialization VARCHAR(50),
    hired_at DATE NOT NULL
);

# ОГРАНИЧЕНИЯ
PRIMARY KEY - первичный ключ(идентификатор) значение всегда уникальное и не пустое
NOT NULL - значение обязательное
UNIQUE - уникальность
CHECK(условие) - проверка на условие
DEFAULT - значение по умолчанию
REFERENCES таблица(колонка) - внешний ключ: значиние должно существовать в таблице к которой мы привязываемся
SERIAL === INT

# создать таблицу course с полями
course_id - SERIAL PRIMARY KEY
title - NOT NULL UNIQUE
category - NOT NULL
price - NUMERIC(10, 2) NOT NULL проверка на то что цена не меньше 0
duration_weeks - проверка прод. > 0
level - ------
is_active - BOOLEAN NOT NULL DEFAULT TRUE
start_date
teacher_id - ---------

# INSERT - добавление данных (DML)
# Структура
добавление одного объекта(запиcи)
# именнованые - с передачей колонок
INSERT INTO <table_name>(column_name1, column_name2)
VALUES(value1, value2)

# позиционные - без передачи
INSERT INTO <table_name>
VALUES(value1, value2)

# Пример
INSERT INTO public.teachers(full_name, email, specialization, hired_at)
VALUES ('Айбек Усенов', 'aibek@gmail.com', 'Data Engineering', '2023-09-01');

# Добавление нескольких объектов
# именнованые - с передачей колонок
INSERT INTO <table_name>(column_name1, column_name2)
VALUES(value1, value2), 
(value1, value2), 
(value1, value2);

# позиционные - без передачи
INSERT INTO <table_name>
VALUES(value1, value2),
(value1, value2), 
(value1, value2);

INSERT INTO public.teachers(full_name, email, specialization, hired_at)
VALUES ('Айгерим Сыдыкова', 'aigerim@gmail.com', 'Python', '2024-02-15'), 

('Нурлан Асанбеков', 'nurlan@gmail.com', 'SQL', '2022-11-10'),
('Динара Алымбекова', 'dinara@gmail.com', 'DA', '2022-01-20');

# Добавить 5 данных в таблицу курсы

INSERT INTO public.course(title, category, price, duration_weeks, level,start_date,teacher_id)
VALUES ('DML', 'DE', '15000', '20', 'intermediate', '2026-11-23', 2), 
('DL', 'DL', '15000', '20', 'intermediate', '2026-12-20', 2),
('Python', 'Python', '20000', '20','intermediate', '2026-11-23', 1), 
('SQL', 'SQL', '22000', '20', 'intermediate', '2025-09-23', 3), 
('DE', 'DE', '25000', '20', 'intermediate', '2026-11-23', 3); 

# SELECT - вытаскивать данные с БД
# структура
SELECT <column_name1>, <column_name2>/  * FROM <talbe_name>
* - все данные

# пример

SELECT * FROM public.teachers;

SELECT email, full_name FROM public.teachers;

SELECT full_name, city, registered_at FROM public.students;

# Псевдонимы и вычисления
<столбец\переменная> AS <новое имя>
# пример
SELECT title AS course_title, price, duration_weeks AS weeks,
ROUND(price/duration_weeks) AS price_per_weeks
FROM public.course;

# ------------Фильтрация----------
.......
WHERE 
SELECT * FROM public.course
WHERE price > 15000 AND level='intermediate';

# BETWEEN
WHERE <column_name>BETWEEN <min_value> AND <max_value>

SELECT * FROM public.course
WHERE price BETWEEN 8000 AND 12000;

# IN - выборка
SELECT * FROM public.students
WHERE city IN ('Ош','Жалал-Абад')

# LIKE\ILIKE
1 _ - один символ
2 % - любое количество символов
# LIKE чуствителен к регистру
SELECT * FROM public.students
WHERE full_name LIKE 'А%'

# ILIKE - нечуствителен к регистру
SELECT * FROM public.students
WHERE full_name ILIKE 'а%';


# IS (проверка на пустоту не делается через =, а через IS)
SELECT * FROM public.course
WHERE start_date IS NULL;

# ---------Сортировка-----------
# Структура
........ ORDER BY <column> (ASC\DESC)
SELECT * FROM public.course ORDER BY price ASC;
SELECT * FROM public.course ORDER BY price DESC;

# LIMIT <количество данных>
SELECT * FROM public.course ORDER BY price DESC LIMIT 3;

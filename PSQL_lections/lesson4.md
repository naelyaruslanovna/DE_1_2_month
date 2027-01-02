# ==== Агрегатные функции GROUP BY, HAVING ========
COUNT(*) ---- считает количество строк --- len(df)
COUNT(<column_name>) - количество не пустых значений --- df['col'].count()
SUM(<column_name>) - суммириует --- sum()
AVG(<column_name>) - среднее - mean()
MIN(<column_name>)/MAX(<column_name>) - мин\макс. -- min()/ max()

# Пример
SELECT 
COUNT(*) AS course_count,
SUM(price) AS total_price,
ROUND(AVG(price), 2) AS avg_price,
MIN(price) AS min_price,
MAX(price) AS max_price
FROM public.courses;

# GROUP BY - делит строки(объекты) на группы по значению колонки и считает агрегат в каждой колонке отдельно
# Cтруктура
    SELECT <column_group>, <agregate func> FROM <table_name>
    GROUP BY <column_group>

# Пример
    SELECT category, COUNT(*) AS courses_count
    FROM public.courses
    GROUP BY category;

# Основное правило в GROUP BY в SELECT вписывается только те колонки по которой идет группировка
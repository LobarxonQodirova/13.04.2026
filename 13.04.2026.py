import sqlite3 as sq1

with sq1.connect("baza") as con:
    cur = con.cursor()
    
# Jadavallarni yaratish
cur.execute("""CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            age INTEGER
            )""")

cur.execute("""CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    product_name TEXT,
    price INTEGER
    )""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (1, 'Durbek', 'Hayotbekov', 16)""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (2, 'Rasul', 'Xakimbayev', 16)""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (3, 'Farhod', 'Abdullayev', 16)""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (4, 'Lobarxon', 'Qodirova', 16)""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (5, 'Navro'zbek', 'Rajabov', 16)""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (6, 'Shoxjaxon', 'Bahtiyorov', 16)""")

cur.execute("""INSERT OR IGNORE INTO students (id, first_name, last_name, age
            VALUES (7, 'Behzod', 'Lozoyev', 16)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 1, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 1, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 1, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 1, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 1, 'Noutbuk', 5000000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 2, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 2, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 2, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 2, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 2, 'Noutbuk', 5000000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 3, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 3, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 3, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 3, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 3, 'Noutbuk', 5000000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 4, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 4, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 4, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 4, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 4, 'Noutbuk', 5000000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 5, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 5, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 5, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 5, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 5, 'Noutbuk', 5000000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 6, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 6, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 6, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 6, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 6, 'Noutbuk', 5000000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (1, 7, 'Uzum', 10000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (2, 7, 'Olma', 5000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (3, 7, 'Anor', 7000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (4, 7, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO xaridlar (id, student_id, product_name, price
            VALUES (5, 7, 'Noutbuk', 5000000)""")

con.commit()
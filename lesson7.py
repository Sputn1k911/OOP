import sqlite3

# A4
connect = sqlite3.connect("data.db")
# Рука с карандашом
cursor = connect.cursor()


cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
        fio VARCHAR (40) NOT NULL,
        age INTEGER NOT NULL,
        hobby TEXT
    )
''')
connect.commit()

# CRUD - Create Read Update Delete

def create_user(fio, age, hobby=None):
    cursor.execute(
        'INSERT INTO users(fio, age, hobby) VALUES(?,?,?)',
        (fio, age, hobby)
    )
    connect.commit()
    print("User added!!")

create_user("Kirito", 22, "Борд-Еда")

def get_users():
    cursor.execute('SELECT * FROM users')
    data = cursor.fetchall()
    # data = cursor.fetchone()
    # data = cursor.fetchmany(3)
    # [, , ]
    for i in data:

        print(f"FIO: {i[0]} AGE: {i[1]} HOBBY{i[2]}")

# get_users()


def update_user(new_fio, row_number):
    cursor.execute(
        'UPDATE users SET fio = ? WHERE rowid = ?',
        (new_fio, row_number)
    )
    connect.commit()
    print("User updated!!")

# update_user("Slava", 2)
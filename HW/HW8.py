import sqlite3
connect = sqlite3.connect('tiponetflix.db')
cursor = connect.cursor()



cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR (40) NOT NULL
    )
''')
connect.commit()
cursor.execute('''
CREATE TABLE IF NOT EXISTS movies(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR (40) NOT NULL,
    genre VARCHAR (40) NOT NULL
    )
''')
connect.commit()
cursor.execute('''
CREATE TABLE IF NOT EXISTS reviews(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    movie_id INTEGER NOT NULL,
    rating FLOAT(1,10) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
        )
    ''')
connect.commit()

def create_user(name):
    cursor.execute(
        'INSERT INTO users(name) VALUES(?)',
        (name,)
    )
    connect.commit()
    print("User added!!")

# create_user("Айбек")
# create_user("Алина")
# create_user("Тимур")
# create_user("Мария")
# create_user("Нурлан")
# create_user("Диана")

def add_movie(title, genre):
    cursor.execute(
        'INSERT INTO movies(title, genre) VALUES(?,?)',
        (title, genre)
    )
    connect.commit()
    print("Movie added!!")
# add_movie("Интерстеллар", "Фантастика")
# add_movie("Начало", "Фантастика")
# add_movie("Джентльмены", "Криминал")
# add_movie("Шрек", "Мультфильм")
# add_movie("Титаник", "Драма")
def add_review(user_id, movie_id, rating):
    cursor.execute(
    'INSERT INTO reviews(user_id, movie_id, rating) VALUES(?,?,?)',
        (user_id,movie_id,rating)
    )
    connect.commit()
    print("Review added!!")

# add_review(1, 1, 10)
# add_review(1, 2, 9)
# add_review(2, 1, 9)
# add_review(2, 3, 6)
# add_review(3, 2, 8)
# add_review(3, 3, 9)
# add_review(4, 4, 10)
# add_review(4, 1, 8)
# add_review(5, 3, 4)
# add_review(6, 4, 7)
def user_movie_rating(id):
    cursor.execute('''
                SELECT users.name, movies.title, reviews.rating
                FROM reviews
                JOIN users ON reviews.user_id = users.id
                JOIN movies ON reviews.movie_id = movies.id
                   WHERE users.id = ?
                   ''',
            (id,))
    for i in cursor.fetchall():
        print(i)

# user_movie_rating(1)
def all_movies():
    cursor.execute('''
        SELECT movies.title, movies.genre, reviews.rating
        FROM movies
        LEFT JOIN reviews ON reviews.movie_id = movies.id
    ''')
    for i in cursor.fetchall():
        print(i)


# all_movies()

def avg_rating():
    cursor.execute('SELECT AVG(rating) FROM reviews')
    print("Сред оценка:", cursor.fetchone()[0])


def max_rating():
    cursor.execute('SELECT MAX(rating) FROM reviews')
    print("Макс оценка:", cursor.fetchone()[0])


def min_rating():
    cursor.execute('SELECT MIN(rating) FROM reviews')
    print("Мин оценка:", cursor.fetchone()[0])


# avg_rating()
# max_rating()
# min_rating()


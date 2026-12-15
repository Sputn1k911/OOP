import _sqlite3
connect = _sqlite3.connect('store.db')
cursor = connect.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price INTEGER NOT NULL,
        quantity INTEGER NOT NULL
    )
''')
connect.commit()

def create_product(name, price, quantity):
    cursor.execute(
    'INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)' ,
    (name, price, quantity))
    print('Added product')

    connect.commit()

# create_product('AWP', 4750, 8)
# create_product('Deagle', 700, 11)
# create_product('AK-47', 2900, 6)


def read_products():
    cursor.execute(''' SELECT * FROM products''')
    sklad = cursor.fetchall()
    for i in sklad:
        print(f'gun: {i[0]} | price: {i[1]} | quantity: {i[2]}')


read_products()

def update_price(id, price):
    cursor.execute(
        'UPDATE products SET price = ? WHERE id = ?',
        (price, id)
    )
    connect.commit()
    print('Updated price')

# update_price(3 , 2700)

def delete_product(id):
    cursor.execute(
        '''DELETE FROM products WHERE id = ?''',
        (id,)
    )
    connect.commit()
    print(f'Deleted product: {id}')

delete_product(2)








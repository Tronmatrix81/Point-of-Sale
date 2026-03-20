import sqlite3

def setup_database():
    # Esto crea el archivo .db en tu carpeta o se conecta si ya existe
    connection = sqlite3.connect("pos.db")
    cursor = connection.cursor()

    # Ejecutamos el SQL. Usamos "IF NOT EXISTS" para que no dé error si corres el código dos veces
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Productos (
            codigo_barras TEXT PRIMARY KEY,
            descripcion TEXT NOT NULL,
            precio_costo REAL NOT NULL,
            precio_venta REAL NOT NULL,
            existencia REAL DEFAULT 0.0
        )
    ''')

    # Insertamos un producto de prueba (usamos IGNORE por si corres el código varias veces)
    cursor.execute('''
        INSERT OR IGNORE INTO Productos (codigo_barras, descripcion, precio_costo, precio_venta, existencia)
        VALUES ('12345', 'Coca Cola 600ml', 12.00, 18.50, 50)
    ''')

    # Guardamos los cambios y cerramos
    connection.commit()
    connection.close()
    print("¡Base de datos conectada y tablas listas!")

# Para probarlo:
if __name__ == "__main__":
    setup_database()
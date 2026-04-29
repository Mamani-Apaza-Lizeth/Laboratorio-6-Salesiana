import sqlite3

def create_database():
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            marca TEXT NOT NULL,
            precio REAL NOT NULL,
            unidades INTEGER NOT NULL
        )
    ''')

    cursor.execute('DELETE FROM productos')

    productos_ejemplo = [
        ('Lápiz Grafito', 'Faber-Castell', 1.20, 100),
        ('Bolígrafo Azul', 'Bic', 0.85, 200),
        ('Cuaderno Universitario', 'Scribe', 3.50, 50),
        ('Resaltador Amarillo', 'Stabilo', 2.10, 75),
        ('Goma de Borrar', 'Pentel', 0.65, 150),
        ('Regla 30cm', 'Maped', 1.45, 60),
        ('Tijeras Punta Roma', 'Maped', 2.90, 40),
        ('Cinta Adhesiva', 'Scotch', 1.75, 80),
        ('Marcador Permanente', 'Sharpie', 4.50, 35),
        ('Corrector Líquido', 'Paper Mate', 3.20, 45),
        ('Pegamento en Barra', 'Pritt', 2.80, 90),
        ('Carpeta Archivadora', 'Oxford', 6.50, 25),
        ('Notas Adhesivas', 'Post-it', 5.20, 70),
        ('Perforadora', 'Maped', 12.00, 15),
        ('Engrapadora', 'Rapid', 18.50, 20),
        ('Grapas', 'Rapid', 2.40, 300),
        ('Compás Escolar', 'Maped', 7.80, 30),
        ('Transportador', 'Faber-Castell', 1.90, 55),
        ('Lápices de Color', 'Faber-Castell', 14.00, 40),
        ('Cartulina Blanca', 'Artesco', 0.90, 500),
        ('Cartulina de Color', 'Artesco', 1.10, 450),
        ('Papel Bond A4', 'Chamex', 45.00, 60),
        ('Folder Manila', 'Standford', 1.50, 200),
        ('Clips Metálicos', 'Acco', 1.30, 250),
        ('Borrador de Pizarra', 'Pilot', 8.50, 18),
        ('Marcador para Pizarra', 'Pilot', 6.20, 65),
        ('Agenda 2026', 'Norma', 25.00, 22),
        ('Calculadora Científica', 'Casio', 120.00, 12),
        ('Portaminas 0.5', 'Pentel', 9.80, 48),
        ('Minas 0.5', 'Pentel', 3.60, 120),
        ('Archivador Palanca', 'Liderpapel', 11.50, 32),
        ('Separadores', 'Oxford', 4.10, 75),
        ('Sobre Manila', 'Artesco', 0.75, 180),
        ('Resma Carta', 'Chamex', 42.00, 55),
        ('Tinta para Sello', 'Pelikan', 7.40, 28),
        ('Sello Fechador', 'Trodat', 35.00, 10),
        ('Pincel Escolar', 'Artesco', 2.50, 85),
        ('Tempera 12 Colores', 'Artesco', 16.00, 38),
        ('Silicona Líquida', 'UHU', 5.90, 42),
        ('Silicona en Barra', 'UHU', 1.60, 110),
        ('Cutter', 'Olfa', 8.20, 27),
        ('Repuesto Cutter', 'Olfa', 3.80, 90),
        ('Tablero Acrílico', 'Quartet', 180.00, 5),
        ('Imanes para Pizarra', 'Quartet', 9.50, 40),
        ('Etiqueta Adhesiva', 'Avery', 6.80, 95),
        ('Porta Documentos', 'Esselte', 13.20, 24),
        ('Bandeja de Escritorio', 'Officeline', 28.00, 14),
        ('Organizador de Lápices', 'Officeline', 15.50, 26),
        ('Cinta Masking', '3M', 4.30, 88),
        ('Papel Fotográfico', 'Epson', 32.00, 16)
    ]

    cursor.executemany('''
        INSERT INTO productos (nombre, marca, precio, unidades)
        VALUES (?, ?, ?, ?)
    ''', productos_ejemplo)

    conn.commit()
    conn.close()
    print("Base de datos creada correctamente con 50 productos.")


if __name__ == '__main__':
    create_database()
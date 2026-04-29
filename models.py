from database import DatabaseConnection


class Producto:
    def __init__(self, id=None, nombre=None, marca=None, precio=None, unidades=None):
        self.id = id
        self.nombre = nombre
        self.marca = marca
        self.precio = precio
        self.unidades = unidades

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'marca': self.marca,
            'precio': self.precio,
            'unidades': self.unidades
        }


class ProductoRepository:
    def __init__(self, db_connection: DatabaseConnection):
        self.db = db_connection

    def buscar(self, nombre=None, marca=None, precio_min=None,
               precio_max=None, unidades_min=None,
               sort_by='nombre', order='asc'):

        columnas_validas = ['nombre', 'marca', 'precio', 'unidades']
        if sort_by not in columnas_validas:
            sort_by = 'nombre'

        if order.lower() not in ['asc', 'desc']:
            order = 'asc'

        query = 'SELECT * FROM productos WHERE 1=1'
        params = []

        if nombre:
            query += ' AND nombre LIKE ?'
            params.append(f'%{nombre}%')

        if marca:
            query += ' AND marca LIKE ?'
            params.append(f'%{marca}%')

        if precio_min is not None:
            query += ' AND precio >= ?'
            params.append(precio_min)

        if precio_max is not None:
            query += ' AND precio <= ?'
            params.append(precio_max)

        if unidades_min is not None:
            query += ' AND unidades >= ?'
            params.append(unidades_min)

        query += f' ORDER BY {sort_by} {order.upper()}'

        rows = self.db.execute_query(query, params)
        return [Producto(**row) for row in rows]
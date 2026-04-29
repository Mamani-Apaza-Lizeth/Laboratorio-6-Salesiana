from flask import Flask, request, jsonify, render_template
from database import DatabaseConnection
from models import ProductoRepository

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/productos', methods=['GET'])
def buscar_productos():
    db_conn = DatabaseConnection()

    try:
        nombre = request.args.get('nombre')
        marca = request.args.get('marca')
        precio_min = request.args.get('precio_min')
        precio_max = request.args.get('precio_max')
        unidades_min = request.args.get('unidades_min')
        sort_by = request.args.get('sort_by', 'nombre')
        order = request.args.get('order', 'asc')

        if precio_min:
            try:
                precio_min = float(precio_min)
            except ValueError:
                return jsonify({'error': 'precio_min debe ser numérico'}), 400
        else:
            precio_min = None

        if precio_max:
            try:
                precio_max = float(precio_max)
            except ValueError:
                return jsonify({'error': 'precio_max debe ser numérico'}), 400
        else:
            precio_max = None

        if unidades_min:
            try:
                unidades_min = int(unidades_min)
                if unidades_min < 0:
                    raise ValueError
            except ValueError:
                return jsonify({'error': 'unidades_min debe ser un entero no negativo'}), 400
        else:
            unidades_min = None

        db_conn.connect()
        repo = ProductoRepository(db_conn)

        productos = repo.buscar(
            nombre=nombre or None,
            marca=marca or None,
            precio_min=precio_min,
            precio_max=precio_max,
            unidades_min=unidades_min,
            sort_by=sort_by,
            order=order
        )

        resultados = [p.to_dict() for p in productos]

        return jsonify({
            'cantidad': len(resultados),
            'productos': resultados,
            'ordenado_por': sort_by,
            'direccion': order
        })

    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

    finally:
        db_conn.close()


if __name__ == '__main__':
    app.run(debug=True, port=5000)
from models.producto import Producto
from models.categoria import Categoria

def analizar_inventario():

    total_productos = Producto.query.count()

    producto_caro = Producto.query.order_by(Producto.precio.desc()).first()

    categoria_popular = Categoria.query.first()

    mensaje = f"""
    Actualmente hay {total_productos} productos en el sistema.
    El producto más caro es {producto_caro.nombre}.
    La categoría más popular parece ser {categoria_popular.nombre}.
    """

    return mensaje
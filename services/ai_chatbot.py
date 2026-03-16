from models.producto import Producto


def asistente_virtual(pregunta):

    pregunta = pregunta.lower()

    if "stock" in pregunta:

        productos = Producto.query.filter(Producto.stock > 0).all()

        nombres = [p.nombre for p in productos]

        return "Productos con stock disponible: " + ", ".join(nombres)


    if "cuantos productos" in pregunta:

        total = Producto.query.count()

        return f"Actualmente hay {total} productos registrados."


    if "caro" in pregunta:

        producto = Producto.query.order_by(Producto.precio.desc()).first()

        return f"El producto más caro es {producto.nombre}."


    return "Soy el asistente virtual del sistema de inventario. Puedes preguntarme sobre productos o stock."
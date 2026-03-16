import openai
from models.producto import Producto
from models.categoria import Categoria

openai.api_key = "TU_API_KEY"


def asistente_virtual(pregunta):

    productos = Producto.query.all()

    datos_productos = []

    for p in productos:
        datos_productos.append(
            f"{p.nombre} precio:{p.precio} stock:{p.stock}"
        )

    contexto = "\n".join(datos_productos)

    prompt = f"""
    Eres un asistente virtual de una ferretería.

    Inventario actual:
    {contexto}

    Usuario pregunta:
    {pregunta}

    Responde de forma clara y útil.
    """

    respuesta = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return respuesta.choices[0].message.content
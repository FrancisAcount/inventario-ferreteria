from flask import render_template, request, redirect
##from flask import render_template,request,redirect
from app import app
from models.producto import Producto
from extensions import db
from flask_login import login_required
from models.categoria import Categoria

##@app.route("/productos")
##@login_required
##def productos():
    
    
   ##lista = Producto.query.all()

  ## return render_template("productos.html",productos=lista)
@app.route("/productos")
@login_required
def productos():

    buscar = request.args.get("buscar")

    if buscar:
        lista = Producto.query.filter(
            Producto.nombre.contains(buscar)
        ).all()
    else:
        lista = Producto.query.all()

    return render_template("productos.html", productos=lista)

@app.route("/producto/crear", methods=["POST"])
def crear_producto():

    nombre = request.form["nombre"]
    precio = request.form["precio"]
    stock = request.form["stock"]
    categoria = request.form["categoria"]

    producto = Producto(
        nombre=nombre,
        precio=precio,
        stock=stock,
        categoria_id=categoria
    )

    db.session.add(producto)
    db.session.commit()

    return redirect("/productos")

@app.route("/producto/eliminar/<int:id>")
def eliminar_producto(id):

    producto = Producto.query.get(id)

    db.session.delete(producto)

    db.session.commit()

    return redirect("/productos")


@app.route("/producto/editar/<int:id>")
def editar_producto(id):

    producto = Producto.query.get(id)

    categorias = Categoria.query.all()

    return render_template(
        "editar_producto.html",
        producto=producto,
        categorias=categorias
    )

@app.route("/producto/actualizar/<int:id>", methods=["POST"])
def actualizar_producto(id):

    producto = Producto.query.get(id)

    producto.nombre = request.form["nombre"]
    producto.precio = request.form["precio"]
    producto.stock = request.form["stock"]
    producto.categoria_id = request.form["categoria"]

    db.session.commit()

    return redirect("/productos")
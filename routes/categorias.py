from flask import render_template,request,redirect
from app import app
from models.categoria import Categoria
from extensions import db
from flask_login import login_required

@app.route("/categorias")
@login_required
def categorias():

    lista = Categoria.query.all()

    return render_template("categorias.html",categorias=lista)


@app.route("/categoria/crear", methods=["POST"])
def crear_categoria():

    nombre = request.form["nombre"]

    categoria = Categoria(nombre=nombre)

    db.session.add(categoria)
    db.session.commit()

    return redirect("/categorias")
from flask import render_template, request, redirect
from app import app
from models.user import User
from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required
from models.producto import Producto
from models.categoria import Categoria
from services.analisis_ai import analizar_inventario
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        nombre = request.form["nombre"]
        email = request.form["email"]

        password = generate_password_hash(request.form["password"])

        user = User(nombre=nombre,email=email,password=password,rol="empleado")

        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password,password):
            login_user(user)
            return redirect("/dashboard")

    return render_template("login.html")


@app.route("/logout")
def logout():
    logout_user()
    return redirect("/login")


@app.route("/dashboard")
@login_required
def dashboard():

    total_productos = Producto.query.count()

    total_categorias = Categoria.query.count()

    total_stock = db.session.query(
        db.func.sum(Producto.stock)
    ).scalar() or 0

    valor_inventario = db.session.query(
        db.func.sum(Producto.precio * Producto.stock)
    ).scalar() or 0
    analisis = analizar_inventario()
    return render_template(
        "dashboard.html",
        total_productos=total_productos,
        total_categorias=total_categorias,
        total_stock=total_stock,
        valor_inventario=valor_inventario,
        analisis=analisis
    )
@app.route("/chatbot_page")
def chatbot_page():
    return render_template("chatbot.html")


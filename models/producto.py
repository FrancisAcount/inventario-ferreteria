from extensions import db

class Producto(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100))

    precio = db.Column(db.Float)

    stock = db.Column(db.Integer)

    categoria_id = db.Column(db.Integer, db.ForeignKey('categoria.id'))

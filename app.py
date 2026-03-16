from flask import Flask
from config import Config
from extensions import db, login_manager, migrate
from models.user import User
import routes.chatbot
app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)
migrate.init_app(app, db)

login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


from routes.auth import *
from routes.categorias import *
from routes.productos import *

if __name__ == "__main__":
    app.run(debug=True)

#@app.route("/dashboard")
#def dashboard():
 #   return render_template("dashboard.html")

#@app.route("/")
#def inicio():
 #   return "Sistema de Inventario funcionando"


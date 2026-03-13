class Config:

    SECRET_KEY = "inventario_secret"

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/inventario_db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
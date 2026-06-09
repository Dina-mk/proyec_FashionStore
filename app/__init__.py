from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
migrate = Migrate()

login_manager.login_view = "auth.login"

def create_app():

    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    # Registrar Blueprints
    from app.auth.routes import auth
    from app.main.routes import main
    from app.products.routes import products
    
    from app import models

    app.register_blueprint(auth)
    app.register_blueprint(main)
    app.register_blueprint(products)

    return app
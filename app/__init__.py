# App Factory (App Initializer)

# Import Libraries
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager


# Creating instance
db = SQLAlchemy()
csrf = CSRFProtect()
login_manager = LoginManager()
login_manager.login_view = 'login'

# Initalizing Flask App and Add Database Configrations
def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'Mabtoor-Mabx'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)
    from .routes.routes import main
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()
    
    return app


# app/__init__.py
# Создание Flask-приложения и подключение SQLAlchemy.

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")
    # Конфигурация: sqlite база в корне проекта
    base_dir = os.path.abspath(os.path.dirname(__file__) + "/..")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(base_dir, "urlshortener.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "dev-secret-please-change"  # для диплома оставим так; в продакшн менять
    db.init_app(app)

    # Импорт модулей маршрутов и моделей (внутри приложения)
    with app.app_context():
        from . import models  # noqa: F401
        from . import views   # noqa: F401
        db.create_all()  # создаёт таблицы автоматически при старте, если их нет

    return app

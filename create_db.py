# create_db.py
# Утилита: создаёт файл БД и таблицы.
# Запуск: python create_db.py

from app import create_app, db

app = create_app()
with app.app_context():
    db.create_all()
    print("DB и таблицы созданы (sqlite: urlshortener.db)")

# run.py
# Запускает Flask-приложение. На Mac в PyCharm можно просто запустить этот файл.

from app import create_app

app = create_app()

if __name__ == "__main__":
    # Запуск в режиме отладки (удалите debug=True для продакшна)
    app.run(host="127.0.0.1", port=5000, debug=True)

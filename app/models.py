# app/models.py
# Описание модели Link — записи о ссылке.

from . import db
from datetime import datetime

class Link(db.Model):
    """
    Модель для хранения оригинальной ссылки, короткого кода и статистики.
    """
    id = db.Column(db.Integer, primary_key=True)  # автонумерация
    original_url = db.Column(db.String(2048), nullable=False)
    short_code = db.Column(db.String(64), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    clicks = db.Column(db.Integer, default=0)
    last_accessed = db.Column(db.DateTime, nullable=True)

    def __repr__(self):
        return f"<Link id={self.id} short_code={self.short_code} url={self.original_url}>"

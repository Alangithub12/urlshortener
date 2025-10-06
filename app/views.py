from flask import current_app as app
from flask import render_template, request, redirect
from .models import Link, db
import string, random
from datetime import datetime

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None
    if request.method == "POST":
        original_url = request.form["url"]

        # Генерация уникального короткого кода
        short_code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
        while Link.query.filter_by(short_code=short_code).first():
            short_code = "".join(random.choices(string.ascii_letters + string.digits, k=6))

        new_link = Link(original_url=original_url, short_code=short_code, created_at=datetime.now())
        db.session.add(new_link)
        db.session.commit()

        short_url = request.host_url + short_code

    return render_template("index.html", short_url=short_url)

@app.route("/<short_code>")
def redirect_to_url(short_code):
    link = Link.query.filter_by(short_code=short_code).first()
    if link:
        return redirect(link.original_url)
    return render_template("404.html"), 404

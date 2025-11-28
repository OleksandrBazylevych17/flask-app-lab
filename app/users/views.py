from flask import render_template, request, redirect, url_for
from . import users_bp

@users_bp.get("/hi/<string:name>")
def greetings(name):
    name = name.upper()
    age = request.args.get("age", None, int)
    return render_template("users/hi.html", name=name, age=age)

@users_bp.get("/admin")
def admin():
    return redirect(url_for("users.greetings", name="ADMINISTRATOR", age=45))

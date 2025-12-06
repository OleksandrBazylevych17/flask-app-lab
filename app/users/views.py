from flask import render_template, request, redirect, url_for, session, flash, make_response
from . import users_bp
from .forms import LoginForm

CORRECT_USERNAME = "user"
CORRECT_PASSWORD = "1234"


@users_bp.route("/hi/<name>")
def greetings(name):
    age = request.args.get('age', 'Unknown')
    return render_template("users/hi.html", name=name.upper(), age=age)


@users_bp.route("/admin")
def admin():
    return redirect(url_for("users.greetings", name="ADMINISTRATOR", age=45))


@users_bp.route("/login", methods=["GET", "POST"])
def login():
    if "user" in session:
        return redirect(url_for("users.profile"))

    form = LoginForm()

    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        remember = form.remember.data

        if username == CORRECT_USERNAME and password == CORRECT_PASSWORD:
            session["user"] = username

            msg = "Ви успішно увійшли!"
            if remember:
                msg += " (Функція 'Запам'ятати мене' активована)"

            flash(msg, "success")
            return redirect(url_for("users.profile"))
        else:
            flash("Невірний логін або пароль", "danger")
            return redirect(url_for("users.login"))

    return render_template("login.html", form=form)


@users_bp.route("/profile")
def profile():
    if "user" not in session:
        flash("Спочатку потрібно увійти!", "danger")
        return redirect(url_for("users.login"))

    username = session["user"]
    cookies = request.cookies
    theme = cookies.get("theme", "light")

    return render_template("profile.html", username=username, cookies=cookies, theme=theme)


@users_bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("Ви вийшли з системи", "info")
    return redirect(url_for("users.login"))


@users_bp.route("/add_cookie", methods=["POST"])
def add_cookie():
    if "user" not in session:
        return redirect(url_for("users.login"))

    key = request.form.get("key")
    value = request.form.get("value")

    resp = make_response(redirect(url_for("users.profile")))
    resp.set_cookie(key, value)

    flash("Cookie added!", "success")
    return resp


@users_bp.route("/delete_cookie", methods=["POST"])
def delete_cookie():
    key = request.form.get("delete_key")

    resp = make_response(redirect(url_for("users.profile")))
    resp.delete_cookie(key)

    flash("Cookie deleted!", "warning")
    return resp


@users_bp.route("/delete_all")
def delete_all():
    resp = make_response(redirect(url_for("users.profile")))
    for key in request.cookies.keys():
        resp.delete_cookie(key)

    flash("All cookies deleted", "danger")
    return resp


@users_bp.route("/theme/<mode>")
def theme(mode):
    resp = make_response(redirect(url_for("users.profile")))
    resp.set_cookie("theme", mode)
    return resp
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user
from app.models import User
from app import db, bcrypt

auth = Blueprint("auth", __name__)

@auth.route("/")
@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and bcrypt.check_password_hash(user.password, password):

            login_user(user)

            return redirect(url_for("main.dashboard"))

        flash("Usuario o contraseña incorrectos")

    return render_template("login.html")


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        user = User(
            username=username,
            email=email,
            password=password_hash
        )

        db.session.add(user)
        db.session.commit()

        flash("Usuario registrado correctamente")

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth.route("/logout")
def logout():

    logout_user()

    return redirect(url_for("auth.login"))
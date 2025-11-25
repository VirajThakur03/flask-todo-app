from flask import Flask, Blueprint, render_template, session, redirect, url_for, request, flash
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models import User

auth_bp = Blueprint("auth",__name__)

# USER_CREDENTIALS = {
#     "username": "admin",
#     "password": "1234"
#     }
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not username or not password:
            flash("Please provide a username and password.", "danger")
            return render_template("register.html")

        # Check if user exists
        existing = User.query.filter_by(username=username).first()
        if existing:
            flash("Username already taken. Choose another.", "danger")
            return render_template("register.html")

        # Create user
        user = User(username=username, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        flash("Registration successful — please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login",methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            session["user"] = user.username
            flash("Login successful!", "success")
            return redirect(url_for("tasks.view_tasks"))
        else:
            flash("Invalid credentials. Please try again.", "danger")

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out.","info")
    return redirect(url_for("auth.login"))


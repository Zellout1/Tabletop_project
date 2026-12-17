from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from flask_login import login_user, logout_user, login_required, current_user

from app.extensions import db
from app.models import User
from app.security import hash_password, verify_password



auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")


        if not email or not username or not password:
            flash("Please fill in all fileds.")
            return redirect(url_for("auth.register"))

        if len(password) < 12:
            flash("Password must be at least 12 caracthers.")
            return redirect(url_for("auth.register"))

        user = User(
            username=username,
            email=email,
            password_hash=hash_password(password)
        )

        try:
            db.session.add(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()
            flash("Username or email already registered.")
            return redirect(url_for("auth.register"))

        flash("Account created successfully!")
        return redirect(url_for("auth.register"))
    
    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        login_identefier = request.form.get("login", "").strip()
        password = request.form.get("password", "")
        print(login_identefier)
        print(password)

        user = db.session.scalar(
            db.select(User).where(
                or_(
                    User.username == login_identefier,
                    User.email == login_identefier
                )
            )
        )
        print(user)
        print(user.password_hash)
        print(verify_password(user.password_hash, password))

        if user and verify_password(user.password_hash, password):
            login_user(user)
            return redirect(url_for("dashboard.home"))

    return render_template("login.html")

@auth_bp.route("/account")
@login_required
def account():
    return render_template("account.html")

@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.")
    return redirect(url_for("auth.login"))


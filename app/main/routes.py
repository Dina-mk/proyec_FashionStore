from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Product

main = Blueprint("main", __name__)

@main.route("/dashboard")
@login_required
def dashboard():

    total_productos = Product.query.count()

    return render_template(
        "dashboard.html",
        total_productos=total_productos,
        usuario=current_user
    )
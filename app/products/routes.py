from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from app.models import Product
from app import db

products = Blueprint("products", __name__)


@products.route("/products")
@login_required
def listar_productos():

    productos = Product.query.all()

    return render_template(
        "products.html",
        productos=productos
    )


@products.route("/products/add", methods=["POST"])
@login_required
def agregar_producto():

    producto = Product(
        nombre=request.form["nombre"],
        categoria=request.form["categoria"],
        precio=float(request.form["precio"]),
        stock=int(request.form["stock"])
    )

    db.session.add(producto)
    db.session.commit()

    return redirect(
        url_for("products.listar_productos")
    )


@products.route("/products/delete/<int:id>")
@login_required
def eliminar_producto(id):

    producto = Product.query.get_or_404(id)

    db.session.delete(producto)

    db.session.commit()

    return redirect(
        url_for("products.listar_productos")
    )
    
@products.route("/products/edit/<int:id>", methods=["GET", "POST"])
@login_required
def editar_producto(id):

    producto = Product.query.get_or_404(id)

    if request.method == "POST":

        producto.nombre = request.form["nombre"]
        producto.categoria = request.form["categoria"]
        producto.precio = float(request.form["precio"])
        producto.stock = int(request.form["stock"])

        db.session.commit()

        return redirect(
            url_for("products.listar_productos")
        )

    return render_template(
        "edit_product.html",
        producto=producto
    )
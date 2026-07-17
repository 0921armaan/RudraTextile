from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required

from models.user import db, User
from models.product import Product
from models.contact import Contact


# ==========================================
# Blueprint
# ==========================================

admin = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


# ==========================================
# Dashboard
# ==========================================

@admin.route("/")
@login_required
def dashboard():

    total_users = User.query.count()

    total_products = Product.query.count()

    total_contacts = Contact.query.count()

    products = Product.query.order_by(
        Product.id.desc()
    ).all()

    return render_template(

        "admin/dashboard.html",

        total_users=total_users,

        total_products=total_products,

        total_contacts=total_contacts,

        products=products

    )


# ==========================================
# Add Product
# ==========================================

@admin.route("/add-product", methods=["GET", "POST"])
@login_required
def add_product():

    if request.method == "POST":

        product = Product(

            name=request.form["name"],

            category=request.form["category"],

            price=float(request.form["price"]),

            stock=int(request.form["stock"]),

            description=request.form["description"]

        )

        db.session.add(product)

        db.session.commit()

        flash(

            "Product Added Successfully.",

            "success"

        )

        return redirect(

            url_for("admin.dashboard")

        )

    return render_template(

        "admin/add_product.html"

    )


# ==========================================
# Delete Product
# ==========================================

@admin.route("/delete-product/<int:id>")
@login_required
def delete_product(id):

    product = Product.query.get_or_404(id)

    db.session.delete(product)

    db.session.commit()

    flash(

        "Product Deleted Successfully.",

        "warning"

    )

    return redirect(

        url_for("admin.dashboard")

    )
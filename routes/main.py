from flask import Blueprint, render_template, request, flash, redirect, url_for

from models.user import db
from models.contact import Contact
from models.product import Product

# ==========================================
# Blueprint
# ==========================================

main = Blueprint(
    "main",
    __name__
)

# ==========================================
# Home
# ==========================================

@main.route("/")
def home():

    products = Product.query.filter_by(
        status=True
    ).limit(6).all()

    return render_template(
        "home.html",
        products=products
    )


# ==========================================
# About
# ==========================================

@main.route("/about")
def about():

    return render_template("about.html")


# ==========================================
# Products
# ==========================================

@main.route("/products")
def products():

    products = Product.query.filter_by(
        status=True
    ).all()

    return render_template(
        "products.html",
        products=products
    )


# ==========================================
# Contact
# ==========================================

@main.route(
    "/contact",
    methods=["GET", "POST"]
)

def contact():

    if request.method == "POST":

        contact = Contact(

            name=request.form["name"],

            email=request.form["email"],

            subject=request.form["subject"],

            message=request.form["message"]

        )

        db.session.add(contact)

        db.session.commit()

        flash(
            "Your message has been sent successfully.",
            "success"
        )

        return redirect(
            url_for("main.contact")
        )

    return render_template(
        "contact.html"
    )
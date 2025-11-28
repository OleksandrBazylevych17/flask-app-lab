from flask import render_template
from . import products_bp

@products_bp.get("/")
def products_list():
    products = ["Laptop", "Phone", "Camera"]
    return render_template("products/list.html", products=products)

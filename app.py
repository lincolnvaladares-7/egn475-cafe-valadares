import os
import db
from db import get_db
from flask import Flask, render_template, abort, request, redirect, url_for
from decimal import Decimal, InvalidOperation

app = Flask(__name__)
app.config["DATABASE"] = os.path.join(
    app.instance_path, "cafe.sqlite"
)

os.makedirs(app.instance_path, exist_ok=True)

db.init_app(app)
SAMPLE_ITEMS = [
    {"id": 1, "name": "Cafe con Leche", "category": "Drinks", "price_cents": 350},
    {"id": 2, "name": "Cuban Coffee", "category": "Drinks", "price_cents": 250},
    {"id": 3, "name": "Cortadito", "category": "Drinks", "price_cents": 300},
    {"id": 4, "name": "Cuban Sandwich", "category": "Food", "price_cents": 950},
    {"id": 5, "name": "Croqueta", "category": "Food", "price_cents": 200},
    {"id": 6, "name": "Guava Pastry", "category": "Dessert", "price_cents": 325},
]

SAMPLE_ORDERS = [
    {"id": 101, "customer": "Maria", "item": "Cafe con Leche", "status": "Pending", "total_cents": 350},
    {"id": 102, "customer": "Carlos", "item": "Cuban Sandwich", "status": "Preparing", "total_cents": 950},
    {"id": 103, "customer": "Ana", "item": "Guava Pastry", "status": "Completed", "total_cents": 325},
]

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/menu")
def menu():
    database = get_db()

    items = database.execute(
        "SELECT * FROM menu_items WHERE available = 1 ORDER BY name"
    ).fetchall()

    return render_template("menu.html", items=items)

@app.route("/menu/<int:item_id>")
def item_detail(item_id):
    database = get_db()

    item = database.execute(
        "SELECT * FROM menu_items WHERE id = ?",
        (item_id,)
    ).fetchone()

    if item is None:
        abort(404)

    return render_template("item.html", item=item)





       

@app.route("/admin/menu/new", methods=["GET", "POST"])
def admin_menu_new():
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()

        try:
            price = Decimal(request.form.get("price", ""))
            if not price.is_finite() or price < 0:
                raise ValueError
            price_cents = int(price.quantize(Decimal("0.01")) * 100)
        except (InvalidOperation, ValueError, OverflowError):
            price_cents = None

        if not name:
            error = "Name is required."
        elif not category:
            error = "Category is required."
        elif price_cents is None:
            error = "Enter a valid price."
        else:
            database = get_db()

            database.execute(
                "INSERT INTO menu_items (name, category, price_cents) VALUES (?, ?, ?)",
                (name, category, price_cents)
            )

            database.commit()

            return redirect(url_for("menu"))

    return render_template("admin_menu_new.html", error=error)



@app.route("/order/new")
def new_order():
    return render_template("order.html", items=SAMPLE_ITEMS)

@app.route("/kitchen")
def kitchen():
    return render_template("kitchen.html", orders=SAMPLE_ORDERS)

@app.route("/orders")
def orders():
    return render_template("orders.html", orders=SAMPLE_ORDERS)

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)

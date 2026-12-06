
from flask import Flask, render_template, request, redirect, url_for, session
app = Flask(__name__)
app.secret_key = "smart_expiry_secret_key"
@app.route("/")
def login():
    return render_template("login.html")

products = [
    {"name": "Milk", "category": "Dairy", "quantity": 10, "expiry_date": "2026-11-25"},
    {"name": "Curd", "category": "Dairy", "quantity": 8, "expiry_date": "2026-11-23"},
    {"name": "Butter", "category": "Dairy", "quantity": 5, "expiry_date": "2026-12-10"},
    {"name": "Cheese", "category": "Dairy", "quantity": 6, "expiry_date": "2026-12-15"},
    {"name": "Rice", "category": "Kirana", "quantity": 25, "expiry_date": "2027-06-15"},
    {"name": "Wheat Flour", "category": "Kirana", "quantity": 15, "expiry_date": "2027-02-20"},
    {"name": "Sugar", "category": "Kirana", "quantity": 20, "expiry_date": "2027-08-10"},
    {"name": "Cooking Oil", "category": "Kirana", "quantity": 12, "expiry_date": "2027-01-15"},
    {"name": "Salt", "category": "Kirana", "quantity": 18, "expiry_date": "2027-12-10"},
    {"name": "Tomato", "category": "Vegetables", "quantity": 10, "expiry_date": "2026-11-22"},
    {"name": "Potato", "category": "Vegetables", "quantity": 20, "expiry_date": "2026-11-30"},
    {"name": "Onion", "category": "Vegetables", "quantity": 15, "expiry_date": "2026-12-05"},
    {"name": "Carrot", "category": "Vegetables", "quantity": 8, "expiry_date": "2026-11-24"},
    {"name": "Cabbage", "category": "Vegetables", "quantity": 6, "expiry_date": "2026-11-26"},
    {"name": "Paracetamol", "category": "Medical", "quantity": 30, "expiry_date": "2027-05-10"},
    {"name": "Cough Syrup", "category": "Medical", "quantity": 10, "expiry_date": "2026-11-28"},
    {"name": "Vitamin Tablets", "category": "Medical", "quantity": 20, "expiry_date": "2027-03-15"},
    {"name": "Antiseptic Cream", "category": "Medical", "quantity": 12, "expiry_date": "2026-10-10"},
    {"name": "Biscuits", "category": "Food Items", "quantity": 25, "expiry_date": "2026-12-20"},
    {"name": "Bread", "category": "Food Items", "quantity": 10, "expiry_date": "2026-11-22"},
    {"name": "Chocolate", "category": "Food Items", "quantity": 15, "expiry_date": "2027-01-10"},
    {"name": "Fruit Juice", "category": "Food Items", "quantity": 12, "expiry_date": "2026-11-27"},
    {"name": "Shampoo", "category": "Personal Care", "quantity": 10, "expiry_date": "2027-04-15"},
    {"name": "Toothpaste", "category": "Personal Care", "quantity": 14, "expiry_date": "2027-07-20"},
    {"name": "Dish Wash Liquid", "category": "Household", "quantity": 9, "expiry_date": "2027-09-10"}
]

# Estimated shelf life in days
shelf_life = {
    "Dairy": 7,
    "Kirana": 180,
    "Vegetables": 7,
    "Medical": 365,
    "Food Items": 30,
    "Personal Care": 365,
    "Household": 365
}

 
@app.route("/login", methods=["POST"])
def login_user():
    email = request.form.get("email")
    password = request.form.get("password")

    if email == "admin@gmail.com" and password == "admin123":
        session["user"] = email
        return redirect(url_for("dashboard"))

    return "Invalid email or password. Please try again."



from datetime import date , timedelta
@app.route("/owner_login", methods=["GET", "POST"])
def owner_login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email == "admin@gmail.com" and password == "admin123":
            session["user"] = email
            session["role"] = "owner"
            return redirect(url_for("dashboard"))

        return "Invalid Owner Login"

    return render_template("owner_login.html")
@app.route("/customer_login", methods=["GET", "POST"])
def customer_login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email == "customer@gmail.com"and password == "customer123":
            session["user"] = email
            session["role"] = "customer"
            return redirect(url_for("customer_dashboard"))

        return "Invalid Customer Login"

    return render_template("customer_login.html")
@app.route("/customer_dashboard")
def customer_dashboard():
    if "user" not in session or session.get("role") != "customer":
        return redirect(url_for("customer_login"))

    today = date.today()

    for product in products:
        expiry = date.fromisoformat(product["expiry_date"])
        days = (expiry - today).days

        if days < 0:
            product["status"] = "Expired"
        elif days <= 30:
            product["status"] = "Expiring Soon"
        else:
            product["status"] = "Safe"

    return render_template("customer_dashboard.html", products=products)
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    today = date.today()

    for product in products:
        expiry = date.fromisoformat(product["expiry_date"])
        days = (expiry - today).days

        if days < 0:
            product["status"] = "Expired"
        elif days <= 30:
            product["status"] = "Expiring Soon"
        else:
            product["status"] = "Safe"

    return render_template("dashboard.html", products=products)

@app.route("/add_product", methods=["GET", "POST"])


def add_product():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        category = request.form.get("category")

        expiry_days = shelf_life.get(category, 30)

        expiry_date = date.today() + timedelta(days=expiry_days)

        new_product = {
            "name": request.form.get("name"),
            "category": category,
            "quantity": int(request.form.get("quantity")),
            "expiry_date": expiry_date.isoformat()
        }

        products.append(new_product)

        return redirect(url_for("dashboard"))

    return render_template("add_product.html")



@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)




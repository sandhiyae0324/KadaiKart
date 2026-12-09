from flask import Flask, render_template, session, redirect, request

app = Flask(__name__)
app.secret_key = "kadiakart123"

@app.route('/')
def home():
    items = [
        {"id": 1, "name": "Rice", "price": 65, "unit": "1 Kg"},
        {"id": 2, "name": "Sugar", "price": 45, "unit": "1Kg"},
        {"id": 3, "name": "Cooking Oil", "price": 150, "unit": "1 Litre"},
        {"id": 4, "name": "Milk", "price": 28, "unit": "1 Litre"},
        {"id": 5, "name": "Toor Dal", "price": 180, "unit": "1 Kg"},
        {"id": 6, "name": "Tea Powder", "price": 120, "unit": "250g"},
        {"id": 7, "name": "Salt", "price": 20, "unit": "1Kg"},
        {"id": 8, "name": "Wheat Flour", "price": 55, "unit": "1Kg"},
        {"id": 9, "name": "Groundnut", "price": 90, "unit": "500g"},
        {"id": 10, "name": "Soap", "price": 35, "unit": "1Pc"}
    ]
    cart = session.get("cart", [])
    search = request.args.get('search', '')
    if search:
        items =[p for p in items if search.lower() in p['name'].lower()]
    return render_template('index.html', items=items, cart_count=len(cart), search=search)

@app.route('/add/<int:item_id>')
def add_to_cart(item_id):
    cart = session.get("cart", [])
    cart.append(item_id)
    session["cart"] = cart
    return redirect("/")

@app.route('/cart')
def cart_page():
    items = [
        {"id": 1, "name": "Rice", "price": 65, "unit": "1 Kg"},
        {"id": 2, "name": "Sugar", "price": 45, "unit": "1Kg"},
        {"id": 3, "name": "Cooking Oil", "price": 150, "unit": "1 Litre"},
        {"id": 4, "name": "Milk", "price": 28, "unit": "1 Litre"},
        {"id": 5, "name": "Toor Dal", "price": 180, "unit": "1 Kg"},
        {"id": 6, "name": "Tea Powder", "price": 120, "unit": "250g"},
        {"id": 7, "name": "Salt", "price": 20, "unit": "1Kg"},
        {"id": 8, "name": "Wheat Flour", "price": 55, "unit": "1Kg"},
        {"id": 9, "name": "Groundnut", "price": 90, "unit": "500g"},
        {"id": 10, "name": "Soap", "price": 35, "unit": "1Pc"}
    ]
    cart_ids = session.get("cart", [])
    cart_items =[item for item in items if item["id"] in cart_ids]
    total = sum(item["price"] for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/login')
def login():
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
















    
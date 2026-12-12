from flask import Flask, render_template, session, redirect, request

app = Flask(__name__)
app.secret_key = "kadiakart123"

used_users = set()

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



@app.route('/add_to_cart/<int:item_id>')
def add_to_cart(item_id):
    cart = session.get('cart', [])
    cart.append(item_id)
    session['cart'] = cart
    return redirect('/')    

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
    cart_items = []
    for item in items:
        count = cart_ids.count(item["id"])
        if count > 0:
            new_item = item.copy()
            new_item["qty"] = count
            new_item["total"]= item["price"] * count
            cart_items.append(new_item)
    total = sum(item["total"] for item in cart_items)
    return render_template("cart.html", cart_items=cart_items, total=total)


@app.route('/update_quantity/<int:item_id>/<action>')
def update_quantity(item_id, action):
    cart = session.get('cart', [])
    if action == 'plus':
        cart.append(item_id)
    elif action == 'minus':
        if item_id in cart:
            cart.remove(item_id)
    session['cart'] = cart
    return redirect('/cart')

@app.route('/remove/<int:item_id>')
def remove_item(item_id):
    cart = session.get('cart', [])
    cart = [i for i in cart if i != item_id]
    session['cart'] = cart
    return redirect('/cart')    

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if "@" not in username or "." not in username or len(password)<4:
            return render_template('login.html', error="Please enter valid username and password!")
        
        if username in used_users:
            return render_template('login.html', error="This Email ID is already used!")
        
        used_users.add(username)
        return redirect('/')
    return render_template('login.html')

@app.route('/checkout')
def checkout():
    return render_template('checkout.html')

@app.route('/place_order', methods=['POST'])
def place_order():
    name= request.form['name']
    phone = request.form['phone']
    if len(phone) != 10 or not phone.isdigit():
        return "<h1 style='text-align:center;'>Please Enter a Valid 10-Digit</h1><br><a href='/checkout' style='display:block; text-align:center;'>Back</a>"
    return f"<h1 style='text-align:center; margin-top:100px;'>Order Placed {name}! </h1>"

if __name__ == '__main__':
    app.run(debug=True)
















    
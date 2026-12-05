from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home():
    items = [
        {"name": "Rice", "price": 65, "unit": "1 Kg"},
        {"name": "Sugar", "price": 45, "unit": "1Kg"},
        {"name": "Cooking Oil", "price": 150, "unit": "1 Litre"},
        {"name": "Milk", "price": 28, "unit": "1 Litre"},
        {"name": "Toor Dal", "price": 180, "unit": "1 Kg"},
        {"name": "Tea Powder", "price": 120, "unit": "250g"},
        {"name": "Salt", "price": 20, "unit": "1Kg"},
        {"name": "Wheat Flour", "price": 55, "unit": "1Kg"},
        {"name": "Groundnut", "price": 90, "unit": "500g"},
        {"name": "Soap", "price": 35, "unit": "1Pc"}
    ]
    return render_template('index.html', items=items)

@app.route('/login')
def login():
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
















    
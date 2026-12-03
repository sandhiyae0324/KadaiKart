from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Vanakkam KadaiKart!"

app.run(debug=True)
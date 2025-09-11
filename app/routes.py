from flask import render_template
from . import app

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/shop')
def shop():
    return render_template('shop.html')

@app.route('/orders')
def orders():
    return render_template('orders.html')

@app.route('/releases')
def releases():
    return render_template('releases.html')

@app.route('/about')
def about():
    return render_template('about.html')

# app/market/routes.py
from app.market import app # import the app created in app/market/__init__.py
from flask import render_template
from app.market.models import Item, User

@app.route('/')
@app.route('/home')
def home():
    # Query runs at request time when context is already active
    sword = Item.query.all()
    return render_template('home.html', items=sword)

@app.route('/market')
def market_page():
    items = Item.query.all()
    return render_template('market.html', items=items)

@app.route('/user')
def users_page():
    users = User.query.all()
    return render_template('user.html', users=users)


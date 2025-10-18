from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__) # Create an instance of Flask class | __name__ is a special variable in Python that represents the name of the current module.

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///market.db'
db = SQLAlchemy(app) # Create an instance of SQLAlchemy class and bind it to the Flask app instance.


from app.market import routes

# If we import certin files python will try to execture that file line by line.

# The routes module




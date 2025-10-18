from app.market import db
"""
The User module
"""
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(length=30), nullable=False, unique=True)
    email = db.Column(db.String(length=50), nullable=False, unique=True)
    password_hash = db.Column(db.String(length=60), nullable=False, unique=True)
    budget = db.Column(db.Integer, nullable=False, default=1000)
    items = db.relationship('Item', backref="owned_user", lazy=True) # What is owned_user?

    def __repr__(self):
        return f"User {self.user_name}"


# The item table will be created in the market.db file. | The table will be created when the first query is made to the database.
# The table will have the following columns: id, name, price, barcode, description.
class Item(db.Model): # Inherit from db.Model
    id = db.Column(db.Integer, primary_key=True) 
    name = db.Column(db.String(30), nullable=False, unique=True)#30 characters max, cannot be null, must be unique
    price = db.Column(db.Integer(), nullable=False) # Creating price column through the instance of db.Integer
    barcode = db.Column(db.String(12), nullable=False, unique=True)
    description = db.Column(db.String(1024), nullable=False, unique=True)
    owner = db.Column(db.Integer(), db.ForeignKey('user.id'), nullable=True) # What is user.id

    def __repr__(self): # String representation of the object(for debugging & user-friendly printing.)
        return f'Item {self.name}'

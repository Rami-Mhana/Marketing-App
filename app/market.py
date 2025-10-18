

# SQLlite database will be created in the root directory of the project.
# The database file will be named market.db | Why? Because of the three slashes in the URI.
# The three slashes indicate a relative path.
# Four slashes would indicate an absolute path.
# For example: 'sqlite:////C:/path/to/database/market.db'





# self refers to the instance of the class | current instance of the class.

# class User(db.Model): # Inherit from db.Model
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(30), nullable=False, unique=True)
#     email_address = db.Column(db.String(50), nullable=False, unique=True)
#     password_hash = db.Column(db.String(60), nullable=False)
#     budget = db.Column(db.Integer(), nullable=False, default=1000) # Default budget is 1000
#     items = db.relationship('Item', backref='owned_user', lazy=True) # One to many relationship

#     def __repr__(self): # String representation of the object(for debugging)
#         return f'User {self.username}'







# What is app.run()?# app.run() is a method of the Flask class that runs the application on a local development server.
# The host parameter specifies the hostname to listen on. '0.0.0.0' means that the server will be accessible from any IP address.
# The port parameter specifies the port number to listen on. 5000 is the default port for Flask.
# The debug parameter is set to True to enable debug mode.
# What is __name__ == '__main__'?# This condition is true if the script is run directly from the command line, and false if it is imported as a module.

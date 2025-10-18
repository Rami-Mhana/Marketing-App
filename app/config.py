"""
Approach:
Open the IDE
Analyze the files
---
import the os modele to use the built-in logic
but when we use the logic we expect a list of output, and each output will be an input to 
our use case or problem, and the whole program is build and design to use the other program
logic but in component-parts world.

so because of that we need to store the reulst from the os model logic in specific 
the abspath function sotre the returned value inside the basedir
after taht we need to do our logic which will be get our abspath directory, but how we can get this value,
well this what the os model will do to us.


"""

import os


basedir = os.path.abspath(os.path.dirname(__file__)) # pass the reletive file.
db_path = os.path.join(basedir, 'instance', 'market.db') # Analogy- Go to our root path, and create the instance directory, and then create the market.db file

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess-this-secret'
    # Add database URI later, e.g., SQLALCHEMY_DATABASE_URI = 'mysql://user:password@host/db_name'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + db_path # Point the creating process to the data from our app using the database URI _ The relative path + 
    # What is this?
    SQLALCHEMY_TRACK_MODIFICATIONS = False # What modification??

    # # Email server settings
    # MAIL_SERVER = os.environ.get('MAIL_SERVER') or 'smtp.googlemail.com'
    # MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    # MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS') is not None
    # MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    # MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')


# Example usage:
import os
from flask_sqlalchemy import SQLAlchemy

# Create the SQLAlchemy instance (without binding to app yet)
db = SQLAlchemy()


def init_db(app):
    """
    Initialize the database with Flask app configuration.
    Dynamically resolves the path to database.db inside the /database folder.
    """
    
    # Get absolute path to parent directory of current file
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    
    # Construct full path to database file in database folder
    db_path = os.path.join(BASE_DIR, 'database', 'database.db',)

    # Configure database URI
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"

    # Disable modification tracking to save memory and improve performance
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Bind the SQLAlchemy instance to the Flask application
    db.init_app(app)

    # Return the initialized db instance for use in other parts of the application
    return db
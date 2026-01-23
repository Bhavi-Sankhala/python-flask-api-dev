from flask import Flask
from .models import init_db

def create_app():
    app = Flask(__name__)

    # Initialize the database (creates tables if not exist)
    init_db()

    # Register API routes
    from .routes import student_routes
    app.register_blueprint(student_routes)

    return app

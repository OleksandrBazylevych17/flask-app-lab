from flask import Flask
from app.users import users_bp

def create_app():
    app = Flask(__name__)

    app.register_blueprint(users_bp, url_prefix="/users")

    return app

app = create_app()

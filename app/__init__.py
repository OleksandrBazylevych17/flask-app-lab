from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from .config import config_map
from sqlalchemy.orm import DeclarativeBase
from flask_migrate import Migrate
import os

from dotenv import load_dotenv
load_dotenv()

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
migrate = Migrate()

def create_app(config_name: str = os.environ.get("FLASK_CONFIG", "dev")) -> Flask:

    app = Flask(__name__)
    app.config.from_object(config_map[config_name])
    print(f"Running in config: {config_name}")

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("404.html"), 404

    db.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        from .views import register_routes
        register_routes(app)
        
        from .users import users_bp
        app.register_blueprint(users_bp, url_prefix="/users")
        
        from .products import products_bp
        app.register_blueprint(products_bp, url_prefix="/products")
        
        from .posts import posts_bp
        app.register_blueprint(posts_bp, url_prefix="/posts")

        if config_name == "test":
            print("Registered routes:")
            for rule in app.url_map.iter_rules():
                print(rule)
     
    return app

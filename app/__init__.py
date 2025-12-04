from flask import Flask

def create_app():
    app = Flask(__name__)
    app.secret_key = "16737838"
    
    from app.views import register_routes
    register_routes(app)
    
    from app.users import users_bp
    app.register_blueprint(users_bp, url_prefix="/users")

    from app.products import products_bp
    app.register_blueprint(products_bp, url_prefix="/products")

    return app

app = create_app()

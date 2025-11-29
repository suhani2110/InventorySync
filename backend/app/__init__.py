from flask import Flask
from flask_cors import CORS
from flask_restx import Api
from .config import Config
from .auth import jwt_required, init_jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    api = Api(app, version='1.0', title='InventorySync API', description='Inventory manager')
    init_jwt(app)

    # register namespaces
    from .routes.items import ns as items_ns
    from .routes.users import ns as users_ns
    api.add_namespace(users_ns, path='/api/users')
    api.add_namespace(items_ns, path='/api/items')

    return app

app = create_app()

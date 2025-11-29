from flask_restx import Namespace, Resource, fields
from ..models import User
from ..auth import create_token
from flask import request

ns = Namespace('users')

login_model = ns.model('Login', {
    'username': fields.String(required=True),
    'password': fields.String(required=True),
})

@ns.route('/register')
class Register(Resource):
    @ns.expect(login_model)
    def post(self):
        data = request.json
        existing = User.find_by_username(data['username'])
        if existing:
            return {'message': 'User exists'}, 400
        user = User.create_user(data['username'], data['password'])
        return {'message': 'User created', 'user': {'username': user['username'], 'role': user['role']}}, 201

@ns.route('/login')
class Login(Resource):
    @ns.expect(login_model)
    def post(self):
        data = request.json
        user = User.verify_user(data['username'], data['password'])
        if not user:
            return {'message': 'Invalid credentials'}, 401
        token = create_token(user)
        return {'token': token, 'user': user}

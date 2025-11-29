import jwt
from functools import wraps
from flask import current_app, request, jsonify, g

def init_jwt(app):
    pass  # no init needed for PyJWT; config is read from app

def create_token(user):
    payload = {'username': user['username'], 'role': user.get('role', 'user')}
    token = jwt.encode(payload, current_app.config['JWT_SECRET'], algorithm=current_app.config['JWT_ALGORITHM'])
    return token

def jwt_required(roles=None):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            auth = request.headers.get('Authorization', None)
            if not auth or not auth.startswith('Bearer '):
                return jsonify({'message': 'Missing token'}), 401
            token = auth.split(' ', 1)[1]
            try:
                payload = jwt.decode(token, current_app.config['JWT_SECRET'], algorithms=[current_app.config['JWT_ALGORITHM']])
                g.user = payload
                if roles and payload.get('role') not in roles:
                    return jsonify({'message': 'Insufficient permissions'}), 403
            except jwt.ExpiredSignatureError:
                return jsonify({'message': 'Token expired'}), 401
            except Exception as e:
                return jsonify({'message': 'Invalid token', 'error': str(e)}), 401
            return f(*args, **kwargs)
        return decorated
    return decorator

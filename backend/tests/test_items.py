import pytest
from app import create_app
from app.models import get_db

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c

def test_register_and_login(client):
    # register
    res = client.post('/api/users/register', json={'username':'testu','password':'pass'})
    assert res.status_code in (200,201)
    # login
    res = client.post('/api/users/login', json={'username':'testu','password':'pass'})
    assert res.status_code == 200
    assert 'token' in res.json

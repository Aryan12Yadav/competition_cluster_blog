import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c

def test_home_status(client):
    rv = client.get('/')
    assert rv.status_code == 200

def test_add_post_flow(client):
    # Add a new post
    rv = client.post('/add', data={'title': 'Test title', 'content': 'Test content'}, follow_redirects=True)
    assert rv.status_code == 200
    assert b'Test title' in rv.data

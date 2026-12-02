import json
import os
import pytest
from app import create_app
from app.routes import MESSAGES_FILE

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
    if os.path.exists(MESSAGES_FILE):
        try:
            os.remove(MESSAGES_FILE)
        except OSError:
            pass

def test_homepage_renders(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Alex Morgan" in response.data
    assert b"Portfolio" in response.data

def test_get_projects_api(client):
    response = client.get('/api/projects')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'success'
    assert len(data['projects']) >= 1

def test_get_projects_filter(client):
    response = client.get('/api/projects?category=Python')
    assert response.status_code == 200
    data = json.loads(response.data)
    for proj in data['projects']:
        assert proj['category'].lower() == 'python'

def test_contact_submission_success(client):
    payload = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "message": "Hello, love your work!"
    }
    response = client.post('/api/contact', json=payload)
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['status'] == 'success'

def test_contact_submission_validation(client):
    payload = {
        "name": "Jane Doe",
        "email": "",
        "message": "Hello"
    }
    response = client.post('/api/contact', json=payload)
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['status'] == 'error'

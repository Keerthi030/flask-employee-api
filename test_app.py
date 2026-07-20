import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_employees_empty(client):
    response = client.get('/employees')
    assert response.status_code == 200

def test_add_employee(client):
    response = client.post('/employees', json={
        "name": "Test User",
        "role": "Developer",
        "department": "Engineering"
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Test User"

def test_get_single_employee(client):
    # First add an employee
    client.post('/employees', json={
        "name": "Jane",
        "role": "Manager",
        "department": "HR"
    })
    # Now fetch it
    response = client.get('/employees/1')
    assert response.status_code == 200

def test_get_nonexistent_employee(client):
    response = client.get('/employees/999')
    assert response.status_code == 404

def test_update_employee(client):
    client.post('/employees', json={
        "name": "Original Name",
        "role": "Developer",
        "department": "Engineering"
    })
    response = client.put('/employees/1', json={
        "name": "Updated Name"
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Updated Name"

def test_delete_employee(client):
    client.post('/employees', json={
        "name": "To Delete",
        "role": "Intern",
        "department": "Sales"
    })
    response = client.delete('/employees/1')
    assert response.status_code == 200
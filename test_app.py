import os
os.environ["DB_NAME"] = "employee_db_test"

import pytest
from app import app, get_db_connection
@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@pytest.fixture(autouse=True)
def clean_database():
    """Runs before and after every test to keep the database clean"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees")
    conn.commit()
    cursor.close()
    conn.close()
    yield
    # Cleanup happens again after test via next test's setup

def test_get_employees_empty(client):
    response = client.get('/employees')
    assert response.status_code == 200
    assert response.get_json() == []

def test_add_employee(client):
    response = client.post('/employees', json={
        "name": "Test User",
        "role": "Developer",
        "department": "Engineering"
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Test User"

def test_add_employee_missing_name(client):
    response = client.post('/employees', json={
        "role": "Developer",
        "department": "Engineering"
    })
    assert response.status_code == 400

def test_get_single_employee(client):
    post_response = client.post('/employees', json={
        "name": "Jane",
        "role": "Manager",
        "department": "HR"
    })
    new_id = post_response.get_json()["id"]

    response = client.get(f'/employees/{new_id}')
    assert response.status_code == 200
    assert response.get_json()["name"] == "Jane"

def test_get_nonexistent_employee(client):
    response = client.get('/employees/9999')
    assert response.status_code == 404

def test_update_employee(client):
    post_response = client.post('/employees', json={
        "name": "Original Name",
        "role": "Developer",
        "department": "Engineering"
    })
    new_id = post_response.get_json()["id"]

    response = client.put(f'/employees/{new_id}', json={
        "name": "Updated Name"
    })
    assert response.status_code == 200
    assert response.get_json()["name"] == "Updated Name"

def test_delete_employee(client):
    post_response = client.post('/employees', json={
        "name": "To Delete",
        "role": "Intern",
        "department": "Sales"
    })
    new_id = post_response.get_json()["id"]

    response = client.delete(f'/employees/{new_id}')
    assert response.status_code == 200

    # Confirm it's really gone
    get_response = client.get(f'/employees/{new_id}')
    assert get_response.status_code == 404
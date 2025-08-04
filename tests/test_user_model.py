import os
import tempfile
import pytest
import sqlite3

# Import the application factory
from app import create_app
from utils.security import hash_password

# Test data
TEST_USER = {
    'name': 'Test User',
    'email': 'test@example.com',
    'password': 'testpassword'
}

@pytest.fixture
def app():
    """Create and configure a Flask app for testing"""
    # Create a temporary file to isolate the database for each test
    db_fd, db_path = tempfile.mkstemp()
    
    app = create_app('testing')
    app.config['DATABASE'] = db_path
    
    # Create the database and load test data
    with app.app_context():
        init_db(db_path)
    
    yield app
    
    # Close and remove the temporary database
    os.close(db_fd)
    os.unlink(db_path)

@pytest.fixture
def client(app):
    """A test client for the app"""
    return app.test_client()

def init_db(db_path):
    """Initialize the test database with test data"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create the users table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        password TEXT NOT NULL
    )
    ''')
    
    # Add a test user
    hashed_password = hash_password(TEST_USER['password'])
    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        (TEST_USER['name'], TEST_USER['email'], hashed_password)
    )
    
    conn.commit()
    conn.close()

def test_get_all_users(client):
    """Test getting all users"""
    response = client.get('/users')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    assert len(json_data['data']) > 0

def test_get_user(client):
    """Test getting a specific user"""
    # Get user with ID 1 (should be the test user)
    response = client.get('/user/1')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    assert json_data['data']['email'] == TEST_USER['email']

def test_create_user(client):
    """Test creating a new user"""
    new_user = {
        'name': 'New User',
        'email': 'new@example.com',
        'password': 'newpassword'
    }
    
    response = client.post('/users', json=new_user)
    assert response.status_code == 201
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    assert json_data['data']['name'] == new_user['name']
    assert json_data['data']['email'] == new_user['email']

def test_update_user(client):
    """Test updating a user"""
    updated_data = {
        'name': 'Updated User',
        'email': 'updated@example.com'
    }
    
    response = client.put('/user/1', json=updated_data)
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    assert json_data['data']['name'] == updated_data['name']
    assert json_data['data']['email'] == updated_data['email']

def test_delete_user(client):
    """Test deleting a user"""
    # First create a user to delete
    new_user = {
        'name': 'Delete Me',
        'email': 'delete@example.com',
        'password': 'deletepassword'
    }
    
    create_response = client.post('/users', json=new_user)
    user_id = create_response.get_json()['data']['id']
    
    # Now delete the user
    response = client.delete(f'/user/{user_id}')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    
    # Verify the user is gone
    get_response = client.get(f'/user/{user_id}')
    assert get_response.status_code == 404

def test_search_users(client):
    """Test searching for users by name"""
    response = client.get('/search?name=Test')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    assert len(json_data['data']) > 0
    assert TEST_USER['name'] in [user['name'] for user in json_data['data']]

def test_login(client):
    """Test user login"""
    # Test with correct credentials
    login_data = {
        'email': TEST_USER['email'],
        'password': TEST_USER['password']
    }
    
    response = client.post('/login', json=login_data)
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    
    # Test with incorrect password
    login_data['password'] = 'wrongpassword'
    response = client.post('/login', json=login_data)
    assert response.status_code == 401
    json_data = response.get_json()
    assert json_data['status'] == 'error'
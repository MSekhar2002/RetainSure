from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from models.user import User
from schemas.user import user_schema, users_schema, user_update_schema, login_schema

# Create a blueprint for user routes
user_bp = Blueprint('user', __name__)

@user_bp.route('/')
def home():
    """Health check endpoint
    
    Returns:
        Response: A simple health check message
    """
    return jsonify({'status': 'success', 'message': 'User Management System API'}), 200

@user_bp.route('/users', methods=['GET'])
def get_all_users():
    """Get all users endpoint
    
    Returns:
        Response: A list of all users
    """
    users = User.get_all()
    return jsonify({'status': 'success', 'data': users_schema.dump(users)}), 200

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user endpoint
    
    Args:
        user_id (int): The ID of the user to retrieve
    
    Returns:
        Response: The user data or an error message
    """
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    return jsonify({'status': 'success', 'data': user_schema.dump(user)}), 200

@user_bp.route('/users', methods=['POST'])
def create_user():
    """Create a new user endpoint
    
    Returns:
        Response: The created user data or validation errors
    """
    try:
        # Validate the request data
        data = user_schema.load(request.json)
    except ValidationError as err:
        return jsonify({'status': 'error', 'message': 'Validation error', 'errors': err.messages}), 400
    
    # Create the user
    user_id = User.create(data['name'], data['email'], data['password'])
    
    # Get the created user
    user = User.get_by_id(user_id)
    
    return jsonify({'status': 'success', 'message': 'User created successfully', 'data': user_schema.dump(user)}), 201

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update a user endpoint
    
    Args:
        user_id (int): The ID of the user to update
    
    Returns:
        Response: The updated user data or an error message
    """
    # Check if the user exists
    if not User.get_by_id(user_id):
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    try:
        # Validate the request data
        data = user_update_schema.load(request.json)
    except ValidationError as err:
        return jsonify({'status': 'error', 'message': 'Validation error', 'errors': err.messages}), 400
    
    # Update the user
    success = User.update(user_id, data['name'], data['email'])
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Failed to update user'}), 500
    
    # Get the updated user
    user = User.get_by_id(user_id)
    
    return jsonify({'status': 'success', 'message': 'User updated successfully', 'data': user_schema.dump(user)}), 200

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete a user endpoint
    
    Args:
        user_id (int): The ID of the user to delete
    
    Returns:
        Response: A success message or an error message
    """
    # Check if the user exists
    if not User.get_by_id(user_id):
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    # Delete the user
    success = User.delete(user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Failed to delete user'}), 500
    
    return jsonify({'status': 'success', 'message': f'User {user_id} deleted successfully'}), 200

@user_bp.route('/search', methods=['GET'])
def search_users():
    """Search users by name endpoint
    
    Returns:
        Response: A list of matching users or an error message
    """
    name = request.args.get('name')
    
    if not name:
        return jsonify({'status': 'error', 'message': 'Name parameter is required'}), 400
    
    users = User.search_by_name(name)
    
    return jsonify({'status': 'success', 'data': users_schema.dump(users)}), 200

@user_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint
    
    Returns:
        Response: User data on successful login or an error message
    """
    try:
        # Validate the request data
        data = login_schema.load(request.json)
    except ValidationError as err:
        return jsonify({'status': 'error', 'message': 'Validation error', 'errors': err.messages}), 400
    
    # Authenticate the user
    user = User.authenticate(data['email'], data['password'])
    
    if not user:
        return jsonify({'status': 'error', 'message': 'Invalid email or password'}), 401
    
    return jsonify({'status': 'success', 'message': 'Login successful', 'data': user_schema.dump(user)}), 200
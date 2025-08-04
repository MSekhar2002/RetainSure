# User Management API

## Overview
This is a refactored version of a legacy user management API. The codebase has been improved for better security, maintainability, and code organization while maintaining the original functionality.

## Getting Started

### Prerequisites
- Python 3.8+ installed

### Setup
```bash
# Clone/download this repository
# Navigate to the assignment directory
cd RetainSure-Messy-Migration

# Install dependencies
pip install -r requirements.txt

# Initialize the database
python init_db.py

# Start the application
python app.py

# The API will be available at http://localhost:5000
```

### Testing the Application
The application provides these endpoints:
- `GET /` - Health check
- `GET /users` - Get all users
- `GET /user/<id>` - Get specific user
- `POST /users` - Create new user
- `PUT /user/<id>` - Update user
- `DELETE /user/<id>` - Delete user
- `GET /search?name=<name>` - Search users by name
- `POST /login` - User login

### Running Tests
```bash
# Run the tests
pytest
```

## Project Structure

```
├── app.py                 # Application entry point
├── config.py              # Configuration settings
├── init_db.py             # Database initialization script
├── requirements.txt       # Project dependencies
├── CHANGES.md             # Documentation of changes made
├── models/                # Database models
│   ├── __init__.py
│   └── user.py            # User model
├── routes/                # API routes
│   ├── __init__.py
│   └── user.py            # User routes
├── schemas/               # Request/response schemas
│   ├── __init__.py
│   └── user.py            # User schemas
├── tests/                 # Test suite
│   ├── __init__.py
│   └── test_user_model.py # User model tests
└── utils/                 # Utility functions
    ├── __init__.py
    ├── db.py              # Database utilities
    └── security.py        # Security utilities
```

## API Documentation

### GET /
Health check endpoint.

**Response:**
```json
{
  "status": "success",
  "message": "User Management System API"
}
```

### GET /users
Get all users.

**Response:**
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com"
    },
    ...
  ]
}
```

### GET /user/<id>
Get a specific user by ID.

**Response:**
```json
{
  "status": "success",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

### POST /users
Create a new user.

**Request:**
```json
{
  "name": "New User",
  "email": "new@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "User created successfully",
  "data": {
    "id": 4,
    "name": "New User",
    "email": "new@example.com"
  }
}
```

### PUT /user/<id>
Update a user.

**Request:**
```json
{
  "name": "Updated Name",
  "email": "updated@example.com"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "User updated successfully",
  "data": {
    "id": 1,
    "name": "Updated Name",
    "email": "updated@example.com"
  }
}
```

### DELETE /user/<id>
Delete a user.

**Response:**
```json
{
  "status": "success",
  "message": "User 1 deleted successfully"
}
```

### GET /search?name=<name>
Search users by name.

**Response:**
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com"
    }
  ]
}
```

### POST /login
User login.

**Request:**
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

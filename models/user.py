from utils.db import query_db, modify_db
from utils.security import hash_password, verify_password

class User:
    """User model for handling user-related database operations"""
    
    @staticmethod
    def get_all():
        """Get all users from the database
        
        Returns:
            list: A list of all users
        """
        return query_db("SELECT id, name, email FROM users")
    
    @staticmethod
    def get_by_id(user_id):
        """Get a user by ID
        
        Args:
            user_id (int): The user ID to look up
        
        Returns:
            dict: The user data or None if not found
        """
        return query_db("SELECT id, name, email FROM users WHERE id = ?", (user_id,), one=True)
    
    @staticmethod
    def create(name, email, password):
        """Create a new user
        
        Args:
            name (str): The user's name
            email (str): The user's email
            password (str): The user's password (will be hashed)
        
        Returns:
            int: The ID of the newly created user
        """
        # Hash the password before storing
        hashed_password = hash_password(password)
        
        return modify_db(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )
    
    @staticmethod
    def update(user_id, name, email):
        """Update a user's information
        
        Args:
            user_id (int): The ID of the user to update
            name (str): The new name
            email (str): The new email
        
        Returns:
            bool: True if the update was successful, False otherwise
        """
        modify_db(
            "UPDATE users SET name = ?, email = ? WHERE id = ?",
            (name, email, user_id)
        )
        
        # Check if the update was successful
        return User.get_by_id(user_id) is not None
    
    @staticmethod
    def delete(user_id):
        """Delete a user
        
        Args:
            user_id (int): The ID of the user to delete
        
        Returns:
            bool: True if the deletion was successful
        """
        modify_db("DELETE FROM users WHERE id = ?", (user_id,))
        
        # If the user no longer exists, deletion was successful
        return User.get_by_id(user_id) is None
    
    @staticmethod
    def search_by_name(name):
        """Search for users by name
        
        Args:
            name (str): The name to search for
        
        Returns:
            list: A list of matching users
        """
        return query_db(
            "SELECT id, name, email FROM users WHERE name LIKE ?", 
            (f'%{name}%',)
        )
    
    @staticmethod
    def authenticate(email, password):
        """Authenticate a user
        
        Args:
            email (str): The user's email
            password (str): The user's password
        
        Returns:
            dict: The user data if authentication is successful, None otherwise
        """
        # Get the user with the given email, including the password for verification
        user = query_db(
            "SELECT id, name, email, password FROM users WHERE email = ?", 
            (email,), 
            one=True
        )
        
        # If no user found or password doesn't match, authentication fails
        if not user or not verify_password(user['password'], password):
            return None
        
        # Remove the password from the user data before returning
        del user['password']
        return user
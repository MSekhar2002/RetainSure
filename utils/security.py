import bcrypt

def hash_password(password):
    """Hash a password using bcrypt
    
    Args:
        password (str): The plain text password to hash
    
    Returns:
        str: The hashed password
    """
    # Generate a salt and hash the password
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    
    # Return the hashed password as a string
    return hashed.decode('utf-8')

def verify_password(stored_password, provided_password):
    """Verify a password against its hash
    
    Args:
        stored_password (str): The stored hashed password
        provided_password (str): The plain text password to verify
    
    Returns:
        bool: True if the password matches, False otherwise
    """
    stored_bytes = stored_password.encode('utf-8')
    provided_bytes = provided_password.encode('utf-8')
    
    # Check if the provided password matches the stored hash
    return bcrypt.checkpw(provided_bytes, stored_bytes)
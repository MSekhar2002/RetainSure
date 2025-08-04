import sqlite3
import bcrypt

def hash_password(password):
    """Hash a password using bcrypt
    
    Args:
        password (str): The plain text password to hash
    
    Returns:
        str: The hashed password
    """
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

# Connect to the database
conn = sqlite3.connect('users.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# Create the users table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
''')

# Check if the table is empty
cursor.execute("SELECT COUNT(*) FROM users")
if cursor.fetchone()[0] == 0:
    # Insert sample users with hashed passwords
    sample_users = [
        ('John Doe', 'john@example.com', hash_password('password123')),
        ('Jane Smith', 'jane@example.com', hash_password('secret456')),
        ('Bob Johnson', 'bob@example.com', hash_password('qwerty789'))
    ]
    
    cursor.executemany(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        sample_users
    )
    
    print("Database initialized with sample data")
else:
    print("Database already contains data, skipping initialization")

# Commit changes and close the connection
conn.commit()
conn.close()
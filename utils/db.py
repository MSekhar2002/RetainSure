import sqlite3
from flask import current_app, g

def get_db():
    """Get a database connection
    
    Returns a database connection that is stored in the application context.
    If no connection exists, a new one is created.
    
    Returns:
        sqlite3.Connection: The database connection
    """
    if 'db' not in g:
        g.db = sqlite3.connect(
            current_app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    
    return g.db

def close_db(e=None):
    """Close the database connection
    
    Removes the database connection from the application context and closes it.
    
    Args:
        e: An optional exception that occurred during the request
    """
    db = g.pop('db', None)
    
    if db is not None:
        db.close()

def init_app(app):
    """Initialize the database utilities with the app
    
    Registers the close_db function to be called when the application context ends.
    
    Args:
        app: The Flask application
    """
    app.teardown_appcontext(close_db)

def query_db(query, args=(), one=False):
    """Execute a database query and return the results
    
    Args:
        query (str): The SQL query to execute
        args (tuple): The parameters to substitute in the query
        one (bool): Whether to return only the first result
    
    Returns:
        list or dict: The query results as a list of dictionaries or a single dictionary
    """
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    
    # Convert row objects to dictionaries
    results = [dict(row) for row in rv]
    
    return (results[0] if results else None) if one else results

def modify_db(query, args=()):
    """Execute a database modification query
    
    Args:
        query (str): The SQL query to execute
        args (tuple): The parameters to substitute in the query
    
    Returns:
        int: The ID of the last modified row
    """
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    last_id = cur.lastrowid
    cur.close()
    
    return last_id
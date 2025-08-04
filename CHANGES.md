# Changes Made to the Codebase

## Major Issues Identified

1. **Security Vulnerabilities**
   - SQL Injection: All database queries were vulnerable to SQL injection attacks due to string formatting
   - Passwords stored in plaintext
   - No input validation
   - Debug mode enabled in production

2. **Poor Code Organization**
   - No separation of concerns (routes, database operations, business logic all mixed)
   - No proper project structure
   - No error handling

3. **Improper API Design**
   - Inconsistent response formats (sometimes strings, sometimes JSON)
   - No proper HTTP status codes
   - No validation of input data

4. **Database Management Issues**
   - Global database connection with `check_same_thread=False` (not thread-safe)
   - No connection pooling or proper resource management

## Changes Made

1. **Project Restructuring**
   - Implemented a modular structure with separation of concerns:
     - Models: Database models and operations
     - Routes: API endpoints
     - Utils: Helper functions and utilities
     - Config: Application configuration
   - Created a proper application factory pattern

2. **Security Improvements**
   - Replaced string-formatted SQL queries with parameterized queries to prevent SQL injection
   - Implemented password hashing using bcrypt
   - Added input validation using Flask-Marshmallow
   - Disabled debug mode in production
   - Added proper error handling for all routes

3. **API Improvements**
   - Standardized response formats (all JSON)
   - Added proper HTTP status codes
   - Implemented consistent error responses
   - Added request validation

4. **Database Management**
   - Implemented proper connection handling with context managers
   - Added a database utility module for common operations
   - Improved resource management

5. **Testing**
   - Added basic unit tests for critical functionality
   - Implemented test fixtures for database operations

## Assumptions and Trade-offs

1. **Assumptions**
   - The API will continue to serve the same endpoints with the same functionality
   - The database schema remains unchanged
   - The application will run in a production environment

2. **Trade-offs**
   - Simplicity vs. Robustness: Chose a balance that improves security and maintainability without over-engineering
   - Did not implement a full ORM to keep changes minimal while addressing security concerns
   - Limited test coverage to focus on critical functionality

## Future Improvements (With More Time)

1. **Enhanced Security**
   - Implement JWT-based authentication
   - Add rate limiting to prevent brute force attacks
   - Add CSRF protection

2. **Database Improvements**
   - Migrate to a proper ORM like SQLAlchemy
   - Implement database migrations
   - Add indexes for performance

3. **API Enhancements**
   - Add API versioning
   - Implement comprehensive input validation
   - Add pagination for list endpoints

4. **Testing and Documentation**
   - Increase test coverage
   - Add integration tests
   - Create API documentation using Swagger/OpenAPI

5. **Deployment**
   - Containerize the application
   - Set up CI/CD pipeline
   - Add monitoring and logging

from flask import Flask, request, jsonify
from datetime import datetime, timezone

from utils.response import (
    format_response,
    success_response,
    not_found_response,
    bad_request_response
)

from utils.validators import (
    positive_integer,
    validate_email,
    validate_field_length,
    validate_payload,
    validate_phone,
    validate_required_fields,
    validate_unique_field
)

from utils.response import format_response, success_response, not_found_response, bad_request_response
from utils.validators import positive_integer, validate_email, validate_field_length, validate_payload, validate_phone, validate_required_fields, validate_unique_field
from flask_sqlalchemy import SQLAlchemy
from database import init_db, db
from models import User


app = Flask(__name__)

# Initialize the database (this sets up the app config and binds db)
init_db(app)

# Optional: create tables if they don't exist
with app.app_context():
    db.create_all()

# ... your endpoints will go here ...

@app.route('/api/v1/user/add', methods=['POST'])
def create_user():
    data = request.get_json()

    # Validate payload exists and is valid JSON
    payload = validate_payload(data)
    if payload:
        return bad_request_response(payload)

    # Validate all required fields are present
    error = (validate_required_fields(data, 'first_name') or 
             validate_required_fields(data, 'last_name') or 
             validate_required_fields(data, 'email') or 
             validate_required_fields(data, 'phone') or 
             validate_field_length(data, 'first_name') or 
             validate_field_length(data, 'last_name'))
    if error:
        return bad_request_response(error)

    # Validate email format
    if not validate_email(data['email']):
        return bad_request_response("Invalid email format")
    
    # Validate phone format
    if not validate_phone(data['phone']):
        return bad_request_response("Phone number must be numeric and at least 11 digits long starting with a valid prefix (070, 080, 090, 081, 091)")
    
    # Check for duplicate email using database query
    if not validate_unique_field(User, 'email', data['email']):
        return bad_request_response(f"User with email '{data['email']}' already exists")
    
    # Check for duplicate phone using database query
    if not validate_unique_field(User, 'phone', data['phone']):
        return bad_request_response(f"User with phone number '{data['phone']}' already exists")
    
    # Create new user instance
    user = User(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email'],
        phone=data['phone']
    )
    
    # Add to session and commit to database
    db.session.add(user)
    db.session.commit()
    
    return success_response("User created successfully", format_response(user.to_dict(), 'user'), 201)

app.route('/api/v1/user/all', methods=['GET'])
def get_users():
    # Query all users from database
    users = User.query.all()

    if not users:
        return success_response("No users at the moment", format_response([], 'users'))
    
    # Convert each user model to dictionary
    users_data = [user.to_dict() for user in users]
    
    return success_response("Users retrieved successfully", format_response(users_data, 'users'))

@app.route('/api/v1/user/<int:user_id>/fetch', methods=['GET'])
def get_user(user_id):
    # Query user by primary key
    user = User.query.get(user_id)
    
    if not user:
        return not_found_response(f"User with id {user_id} not found")
    
    return success_response("User retrieved successfully", format_response(user.to_dict(), 'user'))

@app.route('/api/v1/user/<int:user_id>/update', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    
    # Fetch user from database
    user = User.query.get(user_id)

    # Check if user exists first
    if not user:
        return not_found_response(f"User with id {user_id} not found")

    # Validate payload
    payload = validate_payload(data)
    if payload:
        return bad_request_response(payload)

    # Validate required fields
    error = (validate_required_fields(data, 'first_name') or 
             validate_required_fields(data, 'last_name') or 
             validate_required_fields(data, 'email') or 
             validate_required_fields(data, 'phone') or 
             validate_field_length(data, 'first_name') or 
             validate_field_length(data, 'last_name'))
    if error:
        return bad_request_response(error)

    # Validate email format
    if not validate_email(data['email']):
        return bad_request_response("Invalid email format")
    
    # Validate phone format
    if not validate_phone(data['phone']):
        return bad_request_response("Phone number must be numeric and at least 11 digits long starting with a valid prefix (070, 080, 090, 081, 091)")
    
    # Check for duplicate email (excluding current user)
    if not validate_unique_field(User, 'email', data['email'], exclude_id=user.id):
        return bad_request_response(f"User with email '{data['email']}' already exists")
    
    # Check for duplicate phone (excluding current user)
    if not validate_unique_field(User, 'phone', data['phone'], exclude_id=user.id):
        return bad_request_response(f"User with phone number '{data['phone']}' already exists")
    
    # Update user fields
    user.first_name = data['first_name']
    user.last_name = data['last_name']
    user.email = data['email']
    user.phone = data['phone']
    
    # Commit changes to database
    db.session.commit()
    
    return success_response("User updated successfully", format_response(user.to_dict(), 'user'))

@app.route('/api/v1/user/<int:user_id>/delete', methods=['DELETE'])
def delete_user(user_id):
    # Fetch user from database
    user = User.query.get(user_id)

    # Check if user exists
    if not user:
        return not_found_response(f"User with id {user_id} not found")
    
    # Delete the user from database
    db.session.delete(user)
    db.session.commit()
    
    return success_response("User deleted successfully", {"deleted_id": user_id})


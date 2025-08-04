from marshmallow import fields, validate
from schemas import ma

class UserSchema(ma.Schema):
    """Schema for validating user data"""
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=100))
    email = fields.Email(required=True)
    password = fields.String(load_only=True, required=True, validate=validate.Length(min=8))

    class Meta:
        fields = ('id', 'name', 'email', 'password')

class UserUpdateSchema(ma.Schema):
    """Schema for validating user update data"""
    name = fields.String(required=True, validate=validate.Length(min=1, max=100))
    email = fields.Email(required=True)

    class Meta:
        fields = ('name', 'email')

class LoginSchema(ma.Schema):
    """Schema for validating login data"""
    email = fields.Email(required=True)
    password = fields.String(required=True)

    class Meta:
        fields = ('email', 'password')

# Create schema instances for both single objects and collections
user_schema = UserSchema()
users_schema = UserSchema(many=True)
user_update_schema = UserUpdateSchema()
login_schema = LoginSchema()
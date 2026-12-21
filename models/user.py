from datetime import datetime, timezone
from database import db
from sqlalchemy import event

class User(db.Model):
    """User model for storing user information"""
    __tablename__ = 'users'    #__tablename__: Explicitly sets the database table name

    # Column definitions
    id = db.Column(db.Integer, primary_key=True)  #db.Column(...): Defines each column with its type and constraints
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)     #nullable=False: Field is required at database level
    email = db.Column(db.String(30), unique=True, index=True, nullable=False)    #index=True: Creates database index for faster lookups on email and phone
    phone = db.Column(db.String(15), unique=True, index=True, nullable=False)    #unique=True: Database-level enforcement of uniqueness
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        """String representation for debugging"""
        return f"<User id={self.id}, name={self.first_name} {self.last_name}, email={self.email}>"

    def __str__(self):
        """Human-readable string representation"""
        return f"{self.first_name} {self.last_name}"

    def to_dict(self):
        """Convert model instance to dictionary for JSON serialization"""
        return {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "phone": self.phone,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }


# Event listeners for automatic timestamp management
@event.listens_for(User, 'before_insert')          #Event Listeners: Automatically manage timestamps without manual intervention
def before_insert_user(mapper, connection, target):
    """Automatically set timestamps before inserting"""
    target.created_at = datetime.now(timezone.utc)
    target.updated_at = datetime.now(timezone.utc)

@event.listens_for(User, 'before_update')
def before_update_user(mapper, connection, target):
    """Automatically update timestamp before updating"""
    target.updated_at = datetime.now(timezone.utc)
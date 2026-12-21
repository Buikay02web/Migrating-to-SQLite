# Check for duplicate record to prevent redundancy   
def validate_unique_field(model, field, value, exclude_id=None):
    """ Check if a field value is unique in the database.
        Optionally exclude a specific record ID (useful for updates).
        Returns True if unique, False if duplicate exists.
    """
    # Ensure a valid SQLAlchemy model class is provided
    if not hasattr(model, 'query'):
        raise ValueError("Expected a SQLAlchemy model class with a 'query' attribute.")

    # Ensure the field/column exists in the model
    column_attr = getattr(model, field, None)
    if column_attr is None:
        raise AttributeError(f"Model '{model.__name__}' has no attribute '{field}'")
    
    # Perform case-insensitive uniqueness check
    query = model.query.filter(db.func.lower(column_attr) == value.lower())

    # Exclude the current record during update (to avoid false duplicates)
    if exclude_id is not None:
        query = query.filter(model.id != exclude_id)

    # Check if a conflicting record exists
    existing_record = query.first()

    # Return True if unique, False if duplicate found
    return existing_record is None
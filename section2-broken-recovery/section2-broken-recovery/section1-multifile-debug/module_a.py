"""
User management module
"""

# FIX BUG 8: Move the import inside the function where it is used 
# or import the module itself to break the circular dependency.
import state 

users = []

def add_user():
    """Add a new user"""
    # FIX BUG 9: Use the state module's function to increment
    # instead of trying to modify a local reference to a variable.
    state.increment_count() 
    
    user_id = len(users) + 1
    users.append(f"User_{user_id}")
    
    # FIX BUG 8 (Cont.): Lazy import to avoid circular dependency with module_b
    from module_b import log_analytics
    log_analytics("user_added", user_id)
    
    return user_id


def get_user_list():
    """Get list of all users"""
    return users


def remove_user(user_id):
    """Remove a user"""
    # Note: Using pop(user_id - 1) might lead to index errors if IDs don't match index
    if 0 < user_id <= len(users):
        users.pop(user_id - 1)
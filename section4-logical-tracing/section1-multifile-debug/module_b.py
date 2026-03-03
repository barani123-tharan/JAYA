"""
Analytics module
"""

# FIX BUG 10: Removed the top-level import to break the circular dependency loop.

analytics_log = []


def log_analytics(event_type, user_id):
    """Log analytics event"""
    entry = {
        "event": event_type,
        "user_id": user_id,
        "timestamp": "2026-02-16T14:26:00"
    }
    analytics_log.append(entry)


def get_analytics_summary():
    """Get summary of analytics"""
    # FIX BUG 10: Import module_a locally here. 
    # This only runs when the function is called, long after initial loading.
    from module_a import get_user_list
    
    total_users = len(get_user_list())
    total_events = len(analytics_log)
    
    return {
        "total_users": total_users,
        "total_events": total_events
    }


def clear_analytics():
    """Clear analytics log"""
    global analytics_log
    analytics_log = []
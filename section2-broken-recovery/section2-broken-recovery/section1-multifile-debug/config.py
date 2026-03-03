"""
System configuration - Debugged
"""

# FIXED: Changed from None to 500 to ensure integer validation works.
# Note: Ensure this is >= DEFAULT_CAPACITY.
MAX_USERS = 500  

SYSTEM_NAME = "User Allocation System v2.0"

# System limits
MIN_USERS = 0
DEFAULT_CAPACITY = 100

# REFACTOR: Set to False for production; 
# Ensure your main app logic reads this to toggle logging levels.
DEBUG_MODE = False
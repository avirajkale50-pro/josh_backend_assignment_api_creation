"""
User Model
Manages in-memory dummy data for bike users
"""

# In-memory dummy data
users = [
    {
        "id": 1,
        "name": "Alice",
        "email": "alice@bikes.com",
        "role": "admin"
    },
    {
        "id": 2,
        "name": "Charlie",
        "email": "charlie@bikes.com",
        "role": "rider"
    }
]

next_id = 3


class User:
    """User model class for managing bike users"""
    
    @staticmethod
    def find_all(role=None):
        """
        Get all users, optionally filtered by role
        
        Args:
            role (str, optional): Role filter ('admin' or 'rider')
            
        Returns:
            list: Array of user dictionaries
        """
        if role:
            return [user for user in users if user["role"] == role]
        return users
    
    @staticmethod
    def find_by_id(user_id):
        """
        Find user by ID
        
        Args:
            user_id (int): User ID
            
        Returns:
            dict or None: User dictionary or None if not found
        """
        user_id = int(user_id)
        for user in users:
            if user["id"] == user_id:
                return user
        return None
    
    @staticmethod
    def create(user_data):
        """
        Create a new user
        
        Args:
            user_data (dict): User data (name, email, role)
            
        Returns:
            dict: Created user dictionary with ID
        """
        global next_id
        new_user = {
            "id": next_id,
            "name": user_data["name"],
            "email": user_data["email"],
            "role": user_data.get("role", "rider")
        }
        next_id += 1
        users.append(new_user)
        return new_user

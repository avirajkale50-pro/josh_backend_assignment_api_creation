"""
User Controller
Handles request/response logic for user endpoints
"""

from flask import jsonify, request
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.user import User


class UserController:
    """Controller class for user-related endpoints"""
    
    @staticmethod
    def health_check():
        """
        Health check endpoint handler
        
        Returns:
            tuple: (JSON response, status code)
        """
        return jsonify({"status": "ok"}), 200
    
    @staticmethod
    def get_all_users():
        """
        Get all users, optionally filtered by role
        
        Returns:
            tuple: (JSON response, status code)
        """
        role = request.args.get("role")
        users_list = User.find_all(role)
        return jsonify(users_list), 200
    
    @staticmethod
    def get_user_by_id(user_id):
        """
        Get user by ID
        
        Args:
            user_id (str): User ID from route parameter
            
        Returns:
            tuple: (JSON response, status code)
        """
        user = User.find_by_id(user_id)
        
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        return jsonify(user), 200
    
    @staticmethod
    def create_user():
        """
        Create a new user
        
        Returns:
            tuple: (JSON response, status code)
        """
        data = request.get_json()
        
        # Validation: name and email are required
        if not data or not data.get("name") or not data.get("email"):
            return jsonify({"error": "Name and email are required"}), 400
        
        # Validate role if provided
        role = data.get("role")
        if role and role not in ["admin", "rider"]:
            return jsonify({"error": "Role must be either 'admin' or 'rider'"}), 400
        
        new_user = User.create({
            "name": data["name"],
            "email": data["email"],
            "role": role
        })
        
        return jsonify(new_user), 201

    @staticmethod
    def default_route():
        """
        Default route handler
        
        Returns:
            tuple: (JSON response, status code)
        """
        return jsonify({"message": "Welcome to the Bike API"}), 200
"""
User Routes
Defines API endpoints and maps them to controller methods
"""

from flask import Blueprint
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from controllers.user_controller import UserController

# Create a Blueprint for user routes
user_bp = Blueprint("user", __name__)

# Health check endpoint
user_bp.route("/health", methods=["GET"])(UserController.health_check)

# User endpoints
user_bp.route("/", methods=["GET"])(UserController.default_route)
user_bp.route("/users", methods=["GET"])(UserController.get_all_users)
user_bp.route("/users/<int:user_id>", methods=["GET"])(UserController.get_user_by_id)
user_bp.route("/users", methods=["POST"])(UserController.create_user)

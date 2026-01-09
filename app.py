"""
Main Flask Application
Sets up Flask app and connects routes
"""

from flask import Flask
from routes.user_routes import user_bp

app = Flask(__name__)

# Register routes blueprint
app.register_blueprint(user_bp)

if __name__ == "__main__":
    port = int(5000)
    print(f"Bike API server running on http://localhost:{port}")
    print(f"Health check: http://localhost:{port}/health")
    app.run(host="0.0.0.0", port=port, debug=True)

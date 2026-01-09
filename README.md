# Bike Database REST API (Python/Flask)

A REST API for managing bike users built with Flask following MVC architecture.

## Architecture

This project follows a clear MVC (Model-View-Controller) pattern:

- **Models** (`models/`): Data layer - manages in-memory dummy data
- **Controllers** (`controllers/`): Business logic - handles request/response logic
- **Routes** (`routes/`): Routing layer - maps endpoints to controller methods

## Project Structure

```
bike-api-python/
├── models/
│   └── user.py              # User model with in-memory data
├── controllers/
│   └── user_controller.py   # User controller with request handlers
├── routes/
│   └── user_routes.py       # Route definitions
├── app.py                   # Flask app setup
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Setup

### Ubuntu/Linux Setup

1. Install required packages (if not already installed):
```bash
# Check Python version (should be 3.6+)
python3 --version

# Install python3-venv and pip (required for virtual environments)
sudo apt update
sudo apt install python3-pip python3-venv -y
```

**Note:** The `python3-venv` package is required to create virtual environments on Ubuntu/Debian systems.

2. Create a virtual environment (recommended):
```bash
cd bike-api-python
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start the server:
```bash
python app.py
# or
python3 app.py
```

The server will run on `http://localhost:5000`

### Other Platforms

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## API Endpoints

### 1. Health Check
**GET** `/health`

Returns server status.

**Response (200):**
```json
{
  "status": "ok"
}
```

### 2. Get All Users
**GET** `/users`

Returns a list of all bike users. Supports optional query parameter to filter by role.

**Query Parameters:**
- `role` (optional): Filter by role (`admin` or `rider`)
  - Example: `/users?role=admin`

**Response (200):**
```json
[
  {
    "id": 1,
    "name": "Alice",
    "email": "alice@bikes.com",
    "role": "admin"
  }
]
```

### 3. Get User by ID
**GET** `/users/:id`

Returns a specific user by ID.

**Response (200):**
```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@bikes.com",
  "role": "admin"
}
```

**Error Response (404):**
```json
{
  "error": "User not found"
}
```

### 4. Create User
**POST** `/users`

Creates a new bike user.

**Request Body:**
```json
{
  "name": "Bob",
  "email": "bob@bikes.com",
  "role": "rider"
}
```

**Validations:**
- `name` (required)
- `email` (required)
- `role` (optional, defaults to "rider", must be "admin" or "rider")

**Success Response (201):**
```json
{
  "id": 3,
  "name": "Bob",
  "email": "bob@bikes.com",
  "role": "rider"
}
```

**Error Response (400):**
```json
{
  "error": "Name and email are required"
}
```

## HTTP Status Codes

- `200` - Successful GET request
- `201` - Successful POST request
- `400` - Validation errors
- `404` - Resource not found

## Testing with cURL

```bash
# Health check
curl http://localhost:5000/health

# Get all users
curl http://localhost:5000/users

# Get users by role
curl http://localhost:5000/users?role=admin

# Get user by ID
curl http://localhost:5000/users/1

# Create user
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Bob","email":"bob@bikes.com","role":"rider"}'
```

## Tech Stack

- **Python 3** - Programming language
- **Flask** - Web framework
- **MVC Architecture** - Clear separation of concerns

## Comparison with Node.js Version

This Python/Flask version provides the same functionality as the Node.js/Express version:
- Same endpoints and responses
- Same MVC architecture
- Same validation logic
- Same HTTP status codes

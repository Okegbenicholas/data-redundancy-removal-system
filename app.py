from flask import Flask, request, jsonify
from validator import validate_data
import datetime

app = Flask(__name__)

# Simple in-memory database
user_database = {}

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Data Redundancy Removal System</title>
        <style>
            body { font-family: Arial, sans-serif; text-align: center; padding: 50px; background: #f0f2f5; }
            .container { max-width: 700px; margin: 0 auto; background: white; padding: 40px; border-radius: 10px; }
            h1 { color: #2c3e50; }
            button { padding: 15px 30px; font-size: 18px; background: #27ae60; color: white; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #219653; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Data Redundancy Removal System</h1>
            <p><strong>Server is running successfully!</strong></p>
            <a href="/scan"><button>Start Duplicate Scan</button></a>
        </div>
    </body>
    </html>
    """

@app.route('/scan')
def scan():
    return "<h2>🔍 Duplicate Scanner Initialized</h2><p>Coming soon: full duplicate detection...</p><a href='/'>← Back</a>"

@app.route('/user', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"status": "error", "message": "No JSON data provided"}), 400

        # Clean the input
        name = str(data.get('name', '')).strip()
        email = str(data.get('email', '')).strip().lower()
        phone = str(data.get('phone', '')).strip()

        cleaned_data = {"name": name, "email": email, "phone": phone}

        # Validate
        if not validate_data(name, email, phone):
            return jsonify({"status": "error", "message": "Invalid Data"}), 400

        # Duplicate check
        if email in user_database:
            return jsonify({
                "status": "duplicate",
                "message": "User with this email already exists",
                "data": cleaned_data
            }), 409

        # Add timestamp
        cleaned_data['created_at'] = datetime.datetime.now().isoformat()

        # Save to database
        user_database[email] = cleaned_data

        return jsonify({
            "status": "success",
            "message": "New user added successfully - No duplicates found",
            "data": cleaned_data
        }), 201

    except Exception as e:
        print(f"[ERROR] {datetime.datetime.now()} - {str(e)}")  # Log error
        return jsonify({"status": "error", "message": "Internal server error"}), 500


if __name__ == '__main__':
    print("🚀 Starting Data Redundancy Removal System...")
    print("🌐 Open this link in your browser: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
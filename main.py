from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

# Database configuration
# Use a simple SQLite file for local development. Change as needed.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False) #It cannot be null or empty, and it must be unique across all users.
    email = db.Column(db.String(120), unique=True, nullable=False) # False means each db model must have a value 
    password_hash = db.Column(db.String(125), nullable=False) #It cannot be null or empty, and it will store the hashed version of the user's password for security.

# Method to convert User object to a dictionary for easy JSON serialization
    def to_dict(self):
        return {
            "id" : self.id,
            "username" : self.username,
            "email" :self.email,
            "password_hash" : self.password_hash
        }



with app.app_context():
    db.create_all() # Create tables based on the defined models


# https://wizard.io/
# Route definitions
@app.route('/')
def home():
    return jsonify({"message" :"Welcome to our page"})

# https://wizard.io/users
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    password_hash = data.get("password_hash")
    
    if not username or not email or not password_hash:
        return jsonify({"error": "Missing required fields"}), 400
    if User.query.filter_by(username=username).first() or User.query.filter_by(email=email).first():
        return jsonify({"error": "User already exists"}), 400
    new_user = User(username=username, email=email, password_hash=password_hash)
    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.to_dict()), 201

# https://wizard.io/users
@app.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])

# https://wizard.io/users/<id>
@app.route('/users/<int:id>', methods=['GET'])
def get_user(id):
    user = User.query.get(id)
    if user:
        return jsonify(user.to_dict())
    return jsonify({"error": "User not found"}), 404

# https://wizard.io/users/<id>
@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    user = User.query.get(id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    password_hash = data.get("password_hash")

    if not username or not email or not password_hash:
        return jsonify({"error": "Missing required fields"}), 400

    if User.query.filter_by(username=username).first() and User.query.filter_by(username=username).first().id != id:
        return jsonify({"error": "Username already exists"}), 400

    if User.query.filter_by(email=email).first() and User.query.filter_by(email=email).first().id != id:
        return jsonify({"error": "Email already exists"}), 400

    user.username = username
    user.email = email
    user.password_hash = password_hash
    db.session.commit()

    return jsonify(user.to_dict())

# https://wizard.io/users/<id>
@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    user = User.query.get(id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    db.session.delete(user)
    db.session.commit()

    return jsonify({"message": "User deleted successfully"})

# Run the Flask app

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)

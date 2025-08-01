# VERSIONE CON MongoDB
from flask import request, jsonify, session
from pymongo import MongoClient
import re
from passlib.hash import pbkdf2_sha256

# Mongo configuration
client = MongoClient('mongodb://localhost:27017')
db = client['RESTApi']
collection = db['user']

class User:

    def start_session(self, user):
        user['_id'] = str(user['_id'])
        del user['password']
        session['logged_in'] = True
        session['user'] = user
        return jsonify({
            "message": "User created successfully"
        }), 201

    def registration(self):
        data = request.get_json()

        name = data.get('name', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '').strip()

        # Check fields
        if not name or not email or not password:
            return jsonify({"error": "Please fill all fields"}), 400

        # Check email validity
        email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        if not re.match(email_regex, email):
            return jsonify({"error": "Invalid email format"}), 400

        # Check secure password (at least 6 characters)
        if len(password) < 6:
            return jsonify({"error": "Password must be at least 6 characters"}), 400

        # Check if user already exists
        if collection.find_one({'email': email}):
            return jsonify({"error": "Email already exists"}), 400
        else:
            pwd = pbkdf2_sha256.hash(password)

            # Creazione dell'utente
            user = {
                "name": name,
                "email": email,
                "password": pwd
            }
            collection.insert_one(user)
            return self.start_session(user)

    def check_user(self):
        data = request.get_json()

        email = data.get('email', '').strip().lower()
        password = data.get('password', '').strip()

        # Check for the user
        user = collection.find_one({'email': email})
        if user and pbkdf2_sha256.verify(password, user['password']):
            return self.start_session(user)
        else:
            return jsonify({
                "error": "Unauthorized to access. Invalid credentials."
            }), 401

    @staticmethod
    def get_users():
        try:
            users = list(collection.find({}, {"_id": 0}))
            """users = collection.find()
            for u in users:
                u['_id'] = str(u['_id'])"""

            return jsonify({"users": users}), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @staticmethod
    def get_user_by_email(email):
        try:
            user = collection.find_one({"email": email})
            if user:
                user['_id'] = str(user['_id'])
                return jsonify({"user": user}), 200
            else:
                return jsonify({"error": f"User {email} not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @staticmethod
    def update_user(email):
        try:
            data = request.get_json()
            result = collection.update_one({"email": email}, {"$set": data})

            if result.modified_count > 0:
                return jsonify({"message": f"User {email} updated successfully"}), 200
            else:
                return jsonify({"error": f"User {email} not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @staticmethod
    def delete_user(email):
        try:
            result = collection.delete_one({"email": email})

            if result.deleted_count > 0:
                return jsonify({"message": f"User {email} deleted successfully"}), 200
            else:
                return jsonify({"error": f"User {email} not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500

# VERSIONE CON SQLite
import re
from flask import session, jsonify, request
from passlib.handlers.pbkdf2 import pbkdf2_sha256
from database import get_connection, dict_factory

class User:

    def start_session(self, user):
        del user['password']
        session['logged_in'] = True
        session['user'] = {
            "id": user['id'],
            "name": user['name'],
            "email": user['email']
        }
        return jsonify({
            "message": "User logged successfully"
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

        conn = get_connection()
        conn.row_factory = dict_factory
        cursor = conn.cursor()

        try:
            # Hashing della password con generazione automatica e casuale di un salt
            pwd = pbkdf2_sha256.hash(password)

            cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                           (name, email, pwd))
            conn.commit()
            cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
            user = cursor.fetchone()

            if user is None:
                return jsonify({"error": "User registration failed"}), 404
            else:
                return self.start_session(user)
        except Exception as e:
            conn.rollback()
            return jsonify({"error": str(e)}), 400
        finally:
            conn.close()

    def check_user(self):
        data = request.get_json()

        email = data.get('email', '').strip().lower()
        password = data.get('password', '').strip()

        conn = get_connection()
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
            user = cursor.fetchone()
            if user is None:
                return jsonify({"error": "User not found"}), 404
            elif user and pbkdf2_sha256.verify(password, user["password"]):
                return self.start_session(user)
            else:
                return jsonify({"error": "Invalid credentials"}), 401
        except Exception as e:
            conn.rollback()
            return jsonify({"error": str(e)}), 400
        finally:
            conn.close()

    @staticmethod
    def get_users():
        conn = get_connection()
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()

        for user in users:
            del user['password']

        try:
            if len(users) == 0:
                return jsonify({"error": "No users found"}), 404
            else:
                return jsonify({"users": [dict(user) for user in users]}), 200
        except Exception as e:
            conn.rollback()
            return jsonify({"error": str(e)}), 400
        finally:
            conn.close()

    @staticmethod
    def get_user_by_email(email):
        conn = get_connection()
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()

        try:
            if user is None:
                return jsonify({"error": f"User {email} is not found"}), 404
            else:
                if 'password' in user:
                    del user['password']
                    return jsonify({"user": dict(user)}), 200
        except Exception as e:
            conn.rollback()
            return jsonify({"error": str(e)}), 400
        finally:
            conn.close()

    @staticmethod
    def update_user(email):
        data = request.get_json()
        conn = get_connection()
        conn.row_factory = dict_factory
        cursor = conn.cursor()

        try:
            cursor.execute("UPDATE users SET name = ?, email = ? WHERE email = ?",
                           (data.get('name'), data.get('email'), email))
            conn.commit()

            if cursor.rowcount == 0:
                return jsonify({"error": f"User {email} not updated"}), 404
            else:
                return jsonify({"message": f"User {email} updated successfully" }), 200
        except Exception as e:
            conn.rollback()
            return jsonify({"error": str(e)}), 400
        finally:
            conn.close()

    @staticmethod
    def delete_user(email):
        conn = get_connection()
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM users WHERE email = ?", (email,))
            conn.commit()

            if cursor.rowcount == 0:
                return jsonify({"error": f"User {email} not found"}), 404
            else:
                return jsonify({"message": f"User {email} deleted successfully"}), 200
        except Exception as e:
            conn.rollback()
            return jsonify({"error": str(e)}), 400
        finally:
            conn.close()
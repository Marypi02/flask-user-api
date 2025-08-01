from flask import Blueprint, session, redirect
# from user import User
from user2 import User

user_bp = Blueprint('user', __name__)

user = User()

@user_bp.post('/registration')
def registration():
    return user.registration()

@user_bp.get('/users')
def all_users():
    return user.get_users()

@user_bp.get('/users/<email>')
def user_by_email(email):
    return user.get_user_by_email(email)

@user_bp.put('/users/<email>')
def put_user(email):
    return user.update_user(email)

@user_bp.delete('/users/<email>')
def remove_user(email):
    return user.delete_user(email)

@user_bp.route('/login', methods=['POST'])
def login():
    return user.check_user()

@user_bp.route('/logout', methods=['GET', 'POST'])
def logout():
    session.clear()
    return redirect('/signin')

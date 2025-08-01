from flask import render_template, session, redirect, Blueprint, request
from functools import wraps

auth_bp = Blueprint('auth', __name__)

# Decorators
def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if 'logged_in' in session:
            return f(*args, **kwargs)
        else:
            return redirect('/')

    return wrap

@auth_bp.route('/')
def home():
    return render_template("layout.html")
@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    return render_template("signup.html")

@auth_bp.route('/signin', methods=['GET', 'POST'])
def signin():
    return render_template("login.html")

@auth_bp.route('/review/')
@login_required
def dashboard():
  return render_template('review.html')

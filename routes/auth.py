from flask import Blueprint, request, jsonify
from models import db, Admin
from flask_bcrypt import Bcrypt
import jwt
import datetime
from config import SECRET_KEY

auth = Blueprint("auth", __name__)
bcrypt = Bcrypt()

# SIGNUP
@auth.route("/signup", methods=["POST"])
def signup():
    data = request.json

    if Admin.query.filter_by(email=data['email']).first():
        return jsonify({"error": "Email already exists"}), 400

    hashed_pw = bcrypt.generate_password_hash(data['password']).decode('utf-8')

    user = Admin(
        full_name=data['full_name'],
        email=data['email'],
        password=hashed_pw
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Account created"})


# LOGIN (JWT)
@auth.route("/login", methods=["POST"])
def login():
    data = request.json
    user = Admin.query.filter_by(email=data['email']).first()

    if not user or not bcrypt.check_password_hash(user.password, data['password']):
        return jsonify({"error": "Invalid email or password"}), 401

    token = jwt.encode({
        "user_id": user.id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }, SECRET_KEY, algorithm="HS256")

    return jsonify({
        "message": "Login successful",
        "token": token
    })
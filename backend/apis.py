from flask_restful import Api,Resource
from flask import request
from SHAMA.backend.models import db,User
from werkzeug.security import generate_password_hash,check_password_hash
from flask_jwt_extended import JWTManager,jwt_required,get_jwt_identity,create_access_token

api=Api()
jwt=JWTManager()

class Register(Resource):
    def post(self):
        data=request.get_json()
        if not data or 'name' not in data or 'email' not in data or 'password' not in data or 'phone_number' not in data:
            return{"message":"Provide All The Details"}
        if not all([data['name'],data['email'],data['password'],data['phone_number']]):
            return {"message":"Require All Details"}
        existing_user=User.query.filter_by(email=data['email']).first()
        if existing_user:
            return {"message":"User Already Exists"}
        user=User(name=data['name'],email=data['email'],password=generate_password_hash(data['password']),phone_number=str(data['phone_number']))
        db.session.add(user)
        db.session.commit()
        return {"message":"Registered Successfully!"}
api.add_resource(Register,'/register')

        



class Login(Resource):
    def post(self):
        data=request.get_json()
        if not data  or 'email' not in data or 'password' not in data:
            return{"message":"Provide All The Details"}
        if not all([data['email'],data['password']]):
            return {"message":"Require All Details"}
        user=User.query.filter_by(email=data['email']).first()
        # if not user:
        #     return {"message":"Invalid Credentials"}
        if user and check_password_hash(user.password,data['password']):
            token=create_access_token(identity=user.email)
            return{"message":"Logged in Successfully","token":token,'email':user.email}
        return{"message":"Invalid Credentials"}
            
api.add_resource(Login,'/login')
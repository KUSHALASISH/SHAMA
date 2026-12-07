from flask_restful import Api,Resource
from flask import request
from models import db,User,Message
from werkzeug.security import generate_password_hash,check_password_hash
from flask_jwt_extended import JWTManager,jwt_required,get_jwt_identity,create_access_token
from sqlalchemy import or_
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
        if not data or 'email' not in data or 'password' not in data:
            return {"message":"Please Provide All The Required Fields"},400
        if not all([data['email'],data['password']]):
             return {"message":"Please provide all required fields with data"},400
        user=User.query.filter_by(email=data['email']).first()
        if user and check_password_hash(user.password,data['password']):
                token=create_access_token(identity=user.email)
                return{"message":"Logged in Successfully","email":user.email,"token":token},200
            #remove this elif line later
        elif user and user.password==data['password']:
            token=create_access_token(identity=user.email)
            return{"message":"Logged in Successfully","email":user.email,"token":token},200
        return {"message":"Invalid Credentials!"},401

api.add_resource(Login,'/login')


class UserResource(Resource):
    @jwt_required()
    def get(self):
        email=get_jwt_identity()
        user=User.query.filter_by(email=email).first()
        if not user:
            return {"message":"User not found"}
        
        search_query=request.args.get('q','').strip()
        
        if not search_query:
            return {"message":"Please Provide a search query"}
        
        users=User.query.filter(User.id !=user.id,
                               or_(User.name.ilike(f'%{search_query}%'),
                                   User.phone_number.ilike(f'%{search_query}%')
                                   )
                               ).limit(20).all()
        
        users_data=[]
        for user in users:
            users_data.append({
                "id":user.id,
                "name":user.name,
                "phone_number":user.phone_number
            })
        return {"users_data":users_data}
    
api.add_resource(UserResource,'/search/users')
        

class UserHistory(Resource):
    @jwt_required()
    def get(self, receiver_id):
        email = get_jwt_identity()
        user = User.query.filter_by(email=email).first()

        if not user:
            return {'message': 'Unauthorized'}, 401

        receiver = db.session.get(User, receiver_id)

        if not receiver:
            return {'message': 'User not found'}, 404

        messages = Message.query.filter(
            ((Message.sender_id == user.id) & (Message.receiver_id == receiver_id)) |
            ((Message.sender_id == receiver_id) & (Message.receiver_id == user.id))
        ).order_by(Message.time.asc()).all()

        message_data = []

        for mes in messages:
            message_data.append({
                'message_id': mes.message_id,
                'sender_id': mes.sender_id,
                'receiver_id': mes.receiver_id,
                'message': mes.message,
                'time': mes.time.strftime('%Y-%m-%d %H:%M:%S')
            })

        return {'messages': message_data}


api.add_resource(UserHistory, '/user/history/<int:receiver_id>')
from flask import Flask 
from models import db,User
from werkzeug.security import generate_password_hash,check_password_hash
from dotenv import load_dotenv
from apis import api,jwt
from flask_cors import CORS
load_dotenv()
import os 

app=Flask(__name__)
app.secret_key=os.getenv('APP_SECRET_KEY')



#instance of db
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
db.init_app(app)
api.init_app(app)


#instance of jwt
app.config['JWT_SECRET_KEY']=os.getenv('JWT_SECRET_KEY')
jwt.init_app(app)

#cors
CORS(app,resources={
    r'/*':{
        'origin':["http://localhost:5173","http://127.0.0.1:5000"]
    }
})

#init of socketio
from sockets import socket
socket.init_app(app,cors_allowed_origins=["http://localhost:5173"])













with app.app_context():
    db.create_all()
    members=[{"name":"Bhavana","email":'bhavana@gmail.com',"password":'1234567890',"phone_number":'+91 9989506414'},
             {'name':"Pavani",'email':'pavani@gmail.com','password':'1234567890',"phone_number":'+91 7287847574'},
             {'name':'Ravi','email':'ravi@gmail.com','password':'1234567890','phone_number':'+91 9985522116'},
             {'name':'Sunny','email':'sunny@gamil.com','password':'1234567890',"phone_number":'+91 8247421693'},
             {'name':'Pranusha','email':'pranusha@gmail.com','password':'1234567890','phone_number':'+91 7286861655'},
             {'name':'Prapulla','email':'prapulla@gmail.com','password':'1234567890','phone_number':'+91 8790941243'},
             {'name':'Pallavi','email':'pallavi@gmail.com','password':'1234567890',"phone_number":'+91 9100199600'},
             {'name':'Sony','email':'sony@gmail.com','password':'1234567890','phone_number':'+91 7893855155'}
             ]
    admin=User.query.filter_by(name='KUSHAL').first()
    if not admin:
        admin=User(name='KUSHAL',email='kushalasish.505@gmail.com',password=generate_password_hash('1234567890'),phone_number='+91 8985876455')
        db.session.add(admin)
        db.session.commit()
        
    for mem in members:
        exists=User.query.filter_by(name=mem['name']).first()
        if not exists:
            user=User(name=mem['name'],email=mem['email'],password=mem['password'],phone_number=mem['phone_number'])
            db.session.add(user)
            db.session.commit()
if __name__ =="__main__":
    socket.run(app,debug=True)
    
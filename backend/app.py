from flask import Flask 
from flask_sock import Sock
from SHAMA.backend.models import db,User
from werkzeug.security import generate_password_hash,check_password_hash
from dotenv import load_dotenv
from SHAMA.backend.apis import api,jwt
from flask_cors import CORS
load_dotenv()
import os 

app=Flask(__name__)
app.secret_key=os.getenv('APP_SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
db.init_app(app)
api.init_app(app)

app.config['JWT_SECRET_KEY']=os.getenv('JWT_SECRET_KEY')
jwt.init_app(app)

CORS(app,resources={
    r'/*':{
        'origin':["http://localhost:5173","http://127.0.0.1:5000"]
    }
})


with app.app_context():
    db.create_all()
    admin=User.query.filter_by(name='KUSHAL').first()
    if not admin:
        admin=User(name='KUSHAL',email='kushalasish.505@gmail.com',password=generate_password_hash('8985876455'),phone_number='+91 8985876455')
        db.session.add(admin)
        db.session.commit()
if __name__ =="__main__":
    app.run(debug=True)
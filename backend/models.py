from flask_sqlalchemy import SQLAlchemy
import datetime
db=SQLAlchemy()
class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    email=db.Column(db.String(100),nullable=False,unique=True)
    password=db.Column(db.String(250),nullable=False)
    phone_number=db.Column(db.String(15),nullable=False,unique=True)
    created_at=db.Column(db.DateTime,default=datetime.datetime.utcnow)
    
    sent_messages=db.relationship('Message',backref='sender',foreign_keys='Message.sender_id')
    received_messages=db.relationship('Message',backref='receiver',foreign_keys='Message.receiver_id')
    
class Message(db.Model):
    message_id=db.Column(db.Integer,primary_key=True)
    sender_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    receiver_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    message=db.Column(db.Text,nullable=False)
    time=db.Column(db.DateTime,default=datetime.datetime.utcnow)
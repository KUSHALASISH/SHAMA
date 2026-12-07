from flask_socketio import SocketIO, Namespace,emit, disconnect,join_room
from flask_jwt_extended import decode_token
from flask import request,session
from models import User,db,Message

socket=SocketIO(async_mode='threading')


class MessageNamespace(Namespace):
    def on_connect(self,auth=None):
        if not auth or not auth.get('token'):
            print('Unauthorized(token is missing)')
            disconnect()
            return 
        try:
            token=auth.get('token')
            decoded_token= decode_token(token)
            email=decoded_token['sub']
            user = User.query.filter_by(email=email).first()
            if not user:
                print("Connection rejected: User not found")
                disconnect()
                return
            # Join the authenticated user's private room
            session['user_id']=user.id 
            join_room(f"user_{user.id}")
            print("Authenticated user:", user.email)
            print("Joined private room:", f"user_{user.id}")
            
            
        except Exception as e:
            print("Socket authentication failed:", str(e))
            disconnect()
            return
            
            
            
            
    def on_send_message(self,message):
        session_id=session.get('user_id')
        if not session_id:
            print('sender is not aunthencticated')
            return 
        
        receiver_id=message.get('receiver_id')
        message_text=message.get('message','').strip()
        if not receiver_id or not message_text:
            print('Receiver Message is Missing')
            return 
        receiver=User.query.get(receiver_id)
        if not receiver:
            print('Receiver Not Found')
            return 
        try:
            new_message=Message(sender_id=session_id,receiver_id=receiver_id,message=message_text)
            db.session.add(new_message)
            db.session.commit()
            data={
                'message_id':new_message.message_id,
                'sender_id':session_id,
                'receiver_id':receiver_id,
                'message':message_text,
                'time':new_message.time.strftime('%Y-%m-%d %H:%M:%S')
            }
            emit('new_message', data, room=f"user_{receiver_id}")
            emit('new_message', data, room=f"user_{session_id}")
        except Exception as e:
            db.session.rollback()
            print('Sending message failed',str(e))
            
        
        
        
    def on_disconnect(self,reason=None):
        print("User disconnected to SHAMA")
        
        
socket.on_namespace(MessageNamespace('/chat'))
        
from flask import Blueprint, render_template
from .. import socketio
from flask_socketio import emit

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/chat')
def chat():
    return render_template('chat.html')

@socketio.on('message')
def handle_message(data):
    print(f"Mensagem recebida: {data}")
    emit('render_message', data, broadcast=True)

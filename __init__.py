from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO

db = SQLAlchemy()
socketio = SocketIO()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev_key'
    app.config['SQLALCHEMY_DATABASE_PATH'] = 'sqlite:///social.db'

    db.init_app(app)
    socketio.init_app(app)

    from .routes.main import main_bp
    from .routes.chat import chat_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(chat_bp)

    return app

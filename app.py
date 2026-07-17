import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))from flask import Flask
from extensions import db, login_manager
from models.user import User  # लॉगिन मैनेजर के लिए आवश्यक है

# यहाँ हमने 'routes.' जोड़ दिया है ताकि फोल्डर का सही पता मिल सके
from routes.main import main as main_blueprint
from routes.auth import auth as auth_blueprint
from routes.admin import admin as admin_blueprint

def create_app():
    app = Flask(__name__)
    
    # कॉन्फ़िगरेशन (Configurations)
    app.config['SECRET_KEY'] = 'rudra_textile_secret_key_2026'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # एक्सटेंशन को शुरू करना (Initialize Extensions)
    db.init_app(app)
    login_manager.init_app(app)

    # यूजर लोडर सेटअप (Flask-Login के लिए)
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ब्लूप्रिंट्स को रजिस्टर करना (Register Blueprints)
    app.register_blueprint(main_blueprint)
    app.register_blueprint(auth_blueprint)
    app.register_blueprint(admin_blueprint)

    # डेटाबेस टेबल बनाने के लिए (Create Database Tables)
    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

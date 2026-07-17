import os
import sys

# ऑनलाइन Linux सर्वर (Render) के लिए सबसे सटीक पाथ कॉन्फ़िगरेशन
# यह सर्वर को हर हाल में extensions, models और routes ढूंढने में मदद करेगा
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# पैरेंट डायरेक्टरी को भी जोड़ देते हैं ताकि कोई गुंजाइश न रहे
PARENT_DIR = os.path.dirname(BASE_DIR)
if PARENT_DIR not in sys.path:
    sys.path.insert(0, PARENT_DIR)

from flask import Flask, render_template
from flask_login import LoginManager
from extensions import db
from models.user import User

def create_app():
    app = Flask(__name__)
    
    # सीक्रेट की और डेटाबेस कॉन्फ़िगरेशन
    app.config['SECRET_KEY'] = 'rudra_textile_secret_key_12345'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'rudra.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # एक्सटेंशन इनिशियलाइज़ करना
    db.init_app(app)

    # लॉगिन मैनेजर सेटअप
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ब्लूप्रिंट्स इम्पोर्ट और रजिस्टर करना
    from routes.auth import auth as auth_blueprint
    from routes.main import main as main_blueprint

    app.register_blueprint(auth_blueprint)
    app.register_blueprint(main_blueprint)

    # डेटाबेस टेबल्स बनाना
    with app.app_context():
        # पक्का करना कि instance फोल्डर मौजूद हो
        os.makedirs(os.path.join(BASE_DIR, 'instance'), exist_ok=True)
        db.create_all()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)

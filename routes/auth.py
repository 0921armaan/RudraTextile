from flask import Blueprint, render_template, redirect, url_for, request, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models.user import User  # पक्का करें कि आपके मॉडल का पाथ यही है

auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        # जादू की लाइन: अगर fullname फॉर्म में नहीं है, तो 'username' को ही नाम बना दो
        # इससे NOT NULL constraint का एरर हमेशा के लिए खत्म हो जाएगा
        fullname = request.form.get('fullname') or username 

        if not username or not email or not password:
            flash('कृपया सभी फ़ील्ड भरें।', category='error')
            return redirect(url_for('auth.register'))

        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash('यह ईमेल पता पहले से रजिस्टर्ड है।', category='error')
            return redirect(url_for('auth.register'))

        # पासवर्ड को सुरक्षित रूप से हैश करना
        hashed_password = generate_password_hash(password, method='scrypt')
        
        # fullname को भी डेटाबेस मॉडल में पास कर रहे हैं
        new_user = User(username=username, email=email, password=hashed_password, fullname=fullname)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('आपका खाता सफलतापूर्वक बन गया है! अब आप लॉगिन कर सकते हैं।', category='success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('सफलतापूर्वक लॉगिन हो गया! आपका स्वागत है।', category='success')
            return redirect(url_for('main.home'))
        else:
            flash('गलत ईमेल या पासवर्ड! कृपया दोबारा प्रयास करें।', category='error')
            return redirect(url_for('auth.login'))

    return render_template('login.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('आप सफलतापूर्वक लॉगआउट हो चुके हैं।', category='success')
    return redirect(url_for('main.home'))
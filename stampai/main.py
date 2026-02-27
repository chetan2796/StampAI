from flask import Flask, request, jsonify, render_template, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from authlib.integrations.flask_client import OAuth
import os
import uuid
from dotenv import load_dotenv
from gemini_helper import format_legal_document
from pdf_generator import create_pdf_with_stamp

# Load environment variables from parent directory
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "super-secret-hackathon-key")

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stampai.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Login manager
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

# OAuth Setup
oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=os.getenv("GOOGLE_CLIENT_ID", "dummy_client_id"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET", "dummy_client_secret"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'}
)

# Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(255))
    google_id = db.Column(db.String(255))

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Ensure tables and generated directory exists
with app.app_context():
    db.create_all()
os.makedirs(os.path.join(os.path.dirname(__file__), 'static', 'generated'), exist_ok=True)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user and user.password and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email address already exists')
            return redirect(url_for('register'))
            
        new_user = User(email=email, name=name, password=generate_password_hash(password, method='sha256'))
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/login/google')
def login_google():
    redirect_uri = url_for('authorize_google', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route('/authorize/google')
def authorize_google():
    try:
        token = google.authorize_access_token()
        userinfo = token.get('userinfo')
        if userinfo:
            user = User.query.filter_by(email=userinfo['email']).first()
            if not user:
                user = User(email=userinfo['email'], name=userinfo['name'], google_id=userinfo['sub'])
                db.session.add(user)
                db.session.commit()
            elif not user.google_id:
                # Link account if email matches
                user.google_id = userinfo['sub']
                db.session.commit()
            login_user(user)
            return redirect(url_for('index'))
    except Exception as e:
        flash(f'Error logging in with Google: {str(e)}', 'error')
    return redirect(url_for('login'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    return render_template('index.html', user=current_user)

@app.route('/api/draft', methods=['POST'])
@login_required
def draft_document():
    data = request.json
    user_text = data.get('text', '')
    if not user_text:
        return jsonify({"error": "No text provided"}), 400
    
    formatted_text = format_legal_document(user_text)
    return jsonify({"formatted_text": formatted_text})

@app.route('/api/generate-pdf', methods=['POST'])
@login_required
def generate_pdf():
    data = request.json
    text = data.get('text', '')
    stamp_id = data.get('stamp_id', 'stamp10.png')
    
    if not text:
        return jsonify({"error": "No text to generate PDF"}), 400
    
    filename = f"document_{uuid.uuid4().hex[:8]}.pdf"
    filepath = os.path.join("static", "generated", filename)
    
    try:
        pdf_path = create_pdf_with_stamp(text, stamp_id, filepath)
        pdf_url = f"/static/generated/{filename}"
        return jsonify({"pdf_url": pdf_url})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    debug = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    port = int(os.getenv('PORT', 5000))
    app.run(debug=debug, host='0.0.0.0', port=port)

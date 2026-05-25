import os

from flask import Flask, render_template, request, redirect, url_for

from flask_login import LoginManager, login_user, login_required, logout_user

from werkzeug.security import generate_password_hash, check_password_hash

from models import db, User, Camera, Log

# =========================================

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config['SECRET_KEY'] = 'sentinelx'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'database.db')

db.init_app(app)

# =========================================
# LOGIN MANAGER
# =========================================

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))

# =========================================
# LOGIN
# =========================================

@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']

        user = User.query.filter_by(
            username=username
        ).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            return redirect(url_for('dashboard'))

    return render_template('login.html')

# =========================================
# DASHBOARD
# =========================================

@app.route('/dashboard')
@login_required
def dashboard():

    cameras = Camera.query.all()

    logs = Log.query.order_by(
        Log.created_at.desc()
    ).limit(10)

    total = len(cameras)

    online = len([
        c for c in cameras
        if c.status == "ONLINE"
    ])

    warning = len([
        c for c in cameras
        if c.status == "WARNING"
    ])

    offline = len([
        c for c in cameras
        if c.status == "OFFLINE"
    ])

    offline_list = [
        c for c in cameras
        if c.status == "OFFLINE"
    ]

    return render_template(

        'dashboard.html',

        cameras=cameras,

        logs=logs,

        total=total,

        online=online,

        warning=warning,

        offline=offline,

        offline_list=offline_list
    )

# =========================================
# CAMERAS
# =========================================

@app.route('/cameras')
@login_required
def cameras():

    cameras = Camera.query.all()

    return render_template(
        'cameras.html',
        cameras=cameras
    )

# =========================================
# ADD CAMERA
# =========================================

@app.route('/add_camera', methods=['POST'])
@login_required
def add_camera():

    nova = Camera(

        nome=request.form['nome'],

        ip=request.form['ip']

    )

    db.session.add(nova)

    db.session.commit()

    return redirect(url_for('cameras'))

# =========================================
# DELETE CAMERA
# =========================================

@app.route('/delete_camera/<int:id>')
@login_required
def delete_camera(id):

    cam = Camera.query.get(id)

    if cam:

        db.session.delete(cam)

        db.session.commit()

    return redirect(url_for('cameras'))

# =========================================
# LOGS
# =========================================

@app.route('/logs')
@login_required
def logs():

    logs = Log.query.order_by(
        Log.created_at.desc()
    ).all()

    return render_template(
        'logs.html',
        logs=logs
    )

# =========================================
# LOGOUT
# =========================================

@app.route('/logout')
@login_required
def logout():

    logout_user()

    return redirect(url_for('login'))

# =========================================
# INIT
# =========================================

if __name__ == '__main__':

    with app.app_context():

        db.create_all()

        if not User.query.filter_by(username='admin').first():

            admin = User(

                username='admin',

                password=generate_password_hash('123')
            )

            db.session.add(admin)

            db.session.commit()

    app.run(debug=True)
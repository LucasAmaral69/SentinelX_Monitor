from flask_sqlalchemy import SQLAlchemy

from flask_login import UserMixin

from datetime import datetime

db = SQLAlchemy()

# =========================================
# USER
# =========================================

class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

# =========================================
# CAMERA
# =========================================

class Camera(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(
        db.String(100),
        nullable=False
    )

    ip = db.Column(
        db.String(100),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="OFFLINE"
    )

    last_seen = db.Column(
        db.DateTime
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

# =========================================
# LOGS
# =========================================

class Log(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    camera = db.Column(
        db.String(100)
    )

    status = db.Column(
        db.String(50)
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )
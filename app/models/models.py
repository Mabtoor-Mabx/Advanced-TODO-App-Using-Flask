# Here We will create our Database

# Import libraries
from app import db
from flask_login import UserMixin
from datetime import datetime, timezone

# Creating Class For User Database
class User(UserMixin,db.Model):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(100),  nullable = False, unique = True)
    email = db.Column(db.String(100), nullable = False, unique = True)
    password = db.Column(db.String(100), nullable=False,)
    tasks = db.relationship('Task', backref='owner', lazy=True)

# Creating Class for Task Database
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable = False)
    status = db.Column(db.String(30), default = 'Pending')
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)





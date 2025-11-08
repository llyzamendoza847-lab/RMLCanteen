from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(120))
    is_admin = db.Column(db.Boolean, default=False)
    full_name = db.Column(db.String(120))
    location = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    id_picture = db.Column(db.String(120))

class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    price = db.Column(db.Float)
    sold_out = db.Column(db.Boolean, default=False)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    status = db.Column(db.String(50), default="pending")
    delivery_fee = db.Column(db.Float, default=10.0)
    cod = db.Column(db.Boolean, default=True)

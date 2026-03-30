
from app.extensions import db

class Parcel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tracking_number = db.Column(db.String(50), unique=True)
    sender_name = db.Column(db.String(100))
    receiver_name = db.Column(db.String(100))
    receiver_phone = db.Column(db.String(20))
    pickup_address = db.Column(db.Text)
    delivery_address = db.Column(db.Text)
    status = db.Column(db.String(50), default="Booked")

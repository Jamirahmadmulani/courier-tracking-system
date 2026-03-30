
from flask import Blueprint, render_template, request, redirect, url_for
from app.extensions import db
from app.models.parcel import Parcel
import random

parcel_bp = Blueprint('parcel', __name__)

def generate_tracking():
    return "TRK" + str(random.randint(100000,999999))

@parcel_bp.route('/')
def index():
    return render_template('index.html')

@parcel_bp.route('/book', methods=['GET','POST'])
def book():
    if request.method == 'POST':
        tracking = generate_tracking()

        parcel = Parcel(
            tracking_number=tracking,
            sender_name=request.form['sender'],
            receiver_name=request.form['receiver'],
            receiver_phone=request.form['phone'],
            pickup_address=request.form['pickup'],
            delivery_address=request.form['delivery']
        )

        db.session.add(parcel)
        db.session.commit()

        return render_template('success.html', tracking=tracking)

    return render_template('book.html')


@parcel_bp.route('/admin')
def admin():
    parcels = Parcel.query.all()
    return render_template('admin.html', parcels=parcels)


@parcel_bp.route('/update/<int:id>', methods=['POST'])
def update(id):
    parcel = Parcel.query.get(id)
    parcel.status = request.form['status']
    db.session.commit()
    return redirect(url_for('parcel.admin'))

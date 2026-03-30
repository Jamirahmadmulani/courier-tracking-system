
from flask import Blueprint, render_template, request
from app.models.parcel import Parcel

tracking_bp = Blueprint('tracking', __name__)

@tracking_bp.route('/track', methods=['GET','POST'])
def track():
    parcel = None

    if request.method == 'POST':
        tracking = request.form['tracking']
        parcel = Parcel.query.filter_by(tracking_number=tracking).first()

    return render_template('track.html', parcel=parcel)

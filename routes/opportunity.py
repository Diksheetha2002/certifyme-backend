from flask import Blueprint, request, jsonify
from models import db, Opportunity
from utils.token import token_required   # ✅ separate line

opportunity = Blueprint("opportunity", __name__)


@opportunity.route("/opportunity", methods=["POST"])
@token_required
def create_opportunity(user_id):
    data = request.json

    opp = Opportunity(
        name=data['name'],
        category=data['category'],
        duration=data['duration'],
        start_date=data['start_date'],
        description=data['description'],
        skills=data['skills'],
        future_opportunities=data.get('future_opportunities'),
        max_applicants=data.get('max_applicants'),
        admin_id=user_id
    )

    db.session.add(opp)
    db.session.commit()

    return jsonify({"message": "Opportunity created"})
from flask import Blueprint, jsonify, request
from app.analyzer import classify_ticket
from app.models import db, Ticket

bp = Blueprint("tickets", __name__)


@bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@bp.route("/tickets/analyze", methods=["POST"])
def analyze_ticket():
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON"}), 400

    data = request.get_json()
    message = data.get("message")

    if not isinstance(message, str):
        return jsonify({"error": "'message' must be a string"}), 400

    message = message.strip()

    if not message:
        return jsonify({"error": "'message' cannot be empty"}), 400

    if len(message) > 2000:
        return jsonify({"error": "'message' is too long"}), 400

    analysis = classify_ticket(message)

    ticket = Ticket(
        message=message,
        category=analysis["category"],
        priority=analysis["priority"],
        urgency=analysis["urgency"],
        confidence=analysis["confidence"],
        keywords=",".join(analysis["keywords"]),
        signals=",".join(analysis["signals"]),
    )

    db.session.add(ticket)
    db.session.commit()

    return jsonify(ticket.to_dict()), 200


@bp.route("/tickets", methods=["GET"])
def list_tickets():
    tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    return jsonify([ticket.to_dict() for ticket in tickets]), 200
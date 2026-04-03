from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Ticket(db.Model):
    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    priority = db.Column(db.String(10), nullable=False)
    urgency = db.Column(db.Boolean, nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    keywords = db.Column(db.Text, nullable=False)
    signals = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "message": self.message,
            "category": self.category,
            "priority": self.priority,
            "urgency": self.urgency,
            "confidence": self.confidence,
            "keywords": self.keywords.split(",") if self.keywords else [],
            "signals": self.signals.split(",") if self.signals else [],
            "created_at": self.created_at.isoformat(),
        }
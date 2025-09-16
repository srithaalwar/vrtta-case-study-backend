from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class ProductSubmission(db.Model):
    __tablename__ = "submissions"
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(256), nullable=False)
    materials = db.Column(db.Text, nullable=True)  # JSON string
    weight_grams = db.Column(db.Float, nullable=True)
    transport = db.Column(db.String(64), nullable=True)
    packaging = db.Column(db.String(128), nullable=True)
    gwp = db.Column(db.Float, nullable=True)
    cost = db.Column(db.Float, nullable=True)
    circularity = db.Column(db.Float, nullable=True)
    sustainability_score = db.Column(db.Float, nullable=False)
    rating = db.Column(db.String(4), nullable=False)
    suggestions = db.Column(db.Text, nullable=True)  # JSON string
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

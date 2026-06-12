from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class SequenceResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sample_id = db.Column(db.String(100), nullable=False)
    tool = db.Column(db.String(50))
    metric_name = db.Column(db.String(100))
    metric_value = db.Column(db.String(100))
    created_at = db.Column(db.DateTime)
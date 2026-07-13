from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Campaign(db.Model):
    __tablename__ = 'campaigns'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50))
    budget = db.Column(db.Float)
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='active')
    metrics = db.Column(db.Text)
    business_id = db.Column(db.Integer, db.ForeignKey('businesses.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def get_metrics(self):
        if self.metrics:
            return json.loads(self.metrics)
        return {}
    
    def set_metrics(self, metrics_dict):
        self.metrics = json.dumps(metrics_dict)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'type': self.type,
            'budget': self.budget,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'status': self.status,
            'metrics': self.get_metrics(),
            'business_id': self.business_id,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
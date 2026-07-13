from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    campaign_id = db.Column(db.Integer, db.ForeignKey('campaigns.id'))
    predicted_roi = db.Column(db.Float)
    predicted_reach = db.Column(db.Integer)
    confidence_score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    features = db.Column(db.Text)
    
    def get_features(self):
        if self.features:
            return json.loads(self.features)
        return {}
    
    def set_features(self, features_dict):
        self.features = json.dumps(features_dict)
    
    def to_dict(self):
        return {
            'id': self.id,
            'campaign_id': self.campaign_id,
            'predicted_roi': self.predicted_roi,
            'predicted_reach': self.predicted_reach,
            'confidence_score': self.confidence_score,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'features': self.get_features()
        }
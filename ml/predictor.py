import joblib
import os

class MarketingPredictor:
    def __init__(self, model_path='ml/marketing_model.pkl'):
        self.model = None
        self.scaler = None
        self.feature_names = None
        self.load_model()

    def load_model(self):
        try:
            if os.path.exists('ml/marketing_model.pkl'):
                self.model = joblib.load('ml/marketing_model.pkl')
                self.scaler = joblib.load('ml/scaler.pkl')
                self.feature_names = joblib.load('ml/feature_names.pkl')
                print("Model loaded")
            else:
                print("Model not found. Run train_model.py first.")
        except Exception as e:
            print(f"Error loading model: {e}")

    def predict_roi(self, features_dict):
        if self.model is None:
            return {'roi': 15.5, 'reach': 50000, 'confidence': 0.75, 'message': 'Using default'}
        try:
            features = []
            for f in self.feature_names:
                features.append(float(features_dict.get(f, 0.0)))
            scaled = self.scaler.transform([features])
            pred = self.model.predict(scaled)[0]
            confidence = 0.85  # placeholder
            reach = int(features_dict.get('reach', 0) * (1 + pred/100))
            return {'roi': round(float(pred), 2), 'reach': reach, 'confidence': confidence, 'message': 'Prediction successful'}
        except Exception as e:
            print(f"Prediction error: {e}")
            return {'roi': 12.0, 'reach': 30000, 'confidence': 0.70, 'message': 'Error in prediction'}
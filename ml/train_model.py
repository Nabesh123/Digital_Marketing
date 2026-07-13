import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score
import os

def train_marketing_model():
    data = pd.read_csv('dataset/marketing_dataset.csv')
    features = ['budget', 'reach', 'engagement_rate', 'conversion_rate', 'campaign_duration']
    X = data[features]
    y = data['roi']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    print(f"Model trained successfully! MSE: {mse:.4f}, R²: {r2:.4f}")
    os.makedirs('ml', exist_ok=True)
    joblib.dump(model, 'ml/marketing_model.pkl')
    joblib.dump(scaler, 'ml/scaler.pkl')
    joblib.dump(features, 'ml/feature_names.pkl')
    return model, scaler, features

if __name__ == "__main__":
    train_marketing_model()
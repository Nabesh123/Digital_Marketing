from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime, timedelta
import json
import joblib
import numpy as np
import pandas as pd

from utils.seo import SEOAnalyzer
from utils.budget import BudgetOptimizer
from utils.persona import PersonaGenerator
from utils.sentiment import SentimentAnalyzer
from utils.content_generator import ContentGenerator
from ml.predictor import MarketingPredictor

app = Flask(__name__)
app.config.from_object('config.Config')

db = SQLAlchemy(app)

# Initialize utilities
seo_analyzer = SEOAnalyzer()
budget_optimizer = BudgetOptimizer()
persona_generator = PersonaGenerator()
sentiment_analyzer = SentimentAnalyzer()
content_generator = ContentGenerator()
predictor = MarketingPredictor()

# ------------------- Database Models -------------------
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_admin = db.Column(db.Boolean, default=False)
    business_id = db.Column(db.Integer, db.ForeignKey('businesses.id'))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Business(db.Model):
    __tablename__ = 'businesses'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    industry = db.Column(db.String(50))
    description = db.Column(db.Text)
    target_audience = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    campaigns = db.relationship('Campaign', backref='business', lazy=True)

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

class Prediction(db.Model):
    __tablename__ = 'predictions'
    id = db.Column(db.Integer, primary_key=True)
    campaign_id = db.Column(db.Integer, db.ForeignKey('campaigns.id'))
    predicted_roi = db.Column(db.Float)
    predicted_reach = db.Column(db.Integer)
    confidence_score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    features = db.Column(db.Text)

# Create tables
with app.app_context():
    db.create_all()

# ------------------- Routes -------------------
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm = request.form.get('confirm_password')
        if password != confirm:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('register.html')
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = User.query.get(session['user_id'])
    businesses = Business.query.filter_by(user_id=user.id).all()
    campaigns = []
    for b in businesses:
        campaigns.extend(Campaign.query.filter_by(business_id=b.id).all())
    recent_predictions = Prediction.query.order_by(Prediction.created_at.desc()).limit(5).all()
    total_campaigns = len(campaigns)
    active_campaigns = len([c for c in campaigns if c.status == 'active'])
    total_budget = sum(c.budget or 0 for c in campaigns)
    return render_template('dashboard.html',
                           user=user,
                           businesses=businesses,
                           campaigns=campaigns,
                           total_campaigns=total_campaigns,
                           active_campaigns=active_campaigns,
                           total_budget=total_budget,
                           predictions=recent_predictions)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = User.query.get(session['user_id'])
    if request.method == 'POST':
        email = request.form.get('email')
        current = request.form.get('current_password')
        new = request.form.get('new_password')
        if email and email != user.email:
            if User.query.filter_by(email=email).first():
                flash('Email already in use', 'error')
                return render_template('profile.html', user=user)
            user.email = email
        if current and new:
            if user.check_password(current):
                user.set_password(new)
                flash('Password updated', 'success')
            else:
                flash('Current password incorrect', 'error')
        db.session.commit()
        flash('Profile updated', 'success')
        return redirect(url_for('profile'))
    return render_template('profile.html', user=user)

@app.route('/business', methods=['GET', 'POST'])
def business():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = User.query.get(session['user_id'])
    if request.method == 'POST':
        name = request.form.get('name')
        industry = request.form.get('industry')
        description = request.form.get('description')
        target_audience = request.form.get('target_audience')
        business = Business(name=name, industry=industry,
                            description=description, target_audience=target_audience,
                            user_id=user.id)
        db.session.add(business)
        db.session.commit()
        flash('Business created', 'success')
        return redirect(url_for('business'))
    businesses = Business.query.filter_by(user_id=user.id).all()
    return render_template('business.html', businesses=businesses)

@app.route('/persona')
def persona():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = User.query.get(session['user_id'])
    businesses = Business.query.filter_by(user_id=user.id).all()
    personas = []
    for b in businesses:
        if b.target_audience:
            p = persona_generator.generate_persona(b.target_audience)
            if p:
                personas.append(p)
    return render_template('persona.html', personas=personas)

@app.route('/seo', methods=['GET', 'POST'])
def seo():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    seo_result = None
    keywords = None
    if request.method == 'POST':
        content = request.form.get('content')
        if content:
            seo_result = seo_analyzer.analyze_content(content)
            keywords = seo_analyzer.extract_keywords(content)
    return render_template('seo.html', seo_result=seo_result, keywords=keywords)

@app.route('/content', methods=['GET', 'POST'])
def content():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    generated = None
    if request.method == 'POST':
        content_type = request.form.get('content_type')
        topic = request.form.get('topic')
        tone = request.form.get('tone')
        keywords = request.form.get('keywords')
        if content_type and topic:
            generated = content_generator.generate_content(
                content_type=content_type,
                topic=topic,
                tone=tone,
                keywords=keywords.split(',') if keywords else []
            )
    return render_template('content.html', generated_content=generated)

@app.route('/budget', methods=['GET', 'POST'])
def budget():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    budget_plan = None
    if request.method == 'POST':
        total_budget = float(request.form.get('total_budget', 0))
        channels = request.form.get('channels')
        if total_budget and channels:
            channels_list = [ch.strip() for ch in channels.split(',')]
            budget_plan = budget_optimizer.optimize_budget(total_budget, channels_list)
    return render_template('budget.html', budget_plan=budget_plan)

@app.route('/prediction', methods=['GET', 'POST'])
def prediction():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    prediction_result = None
    user = User.query.get(session['user_id'])
    businesses = Business.query.filter_by(user_id=user.id).all()
    if request.method == 'POST':
        campaign_name = request.form.get('campaign_name')
        business_id = request.form.get('business_id')
        budget = float(request.form.get('budget', 0))
        reach = int(request.form.get('reach', 0))
        engagement_rate = float(request.form.get('engagement_rate', 0))
        # Create campaign
        campaign = Campaign(
            name=campaign_name,
            type='digital',
            budget=budget,
            business_id=int(business_id),
            status='planned'
        )
        db.session.add(campaign)
        db.session.commit()
        # Predict
        features = {
            'budget': budget,
            'reach': reach,
            'engagement_rate': engagement_rate,
            'campaign_type': 'digital'
        }
        prediction_result = predictor.predict_roi(features)
        # Save prediction
        pred = Prediction(
            campaign_id=campaign.id,
            predicted_roi=prediction_result['roi'],
            predicted_reach=prediction_result['reach'],
            confidence_score=prediction_result['confidence'],
            features=json.dumps(features)
        )
        db.session.add(pred)
        db.session.commit()
        flash('Campaign created and prediction generated!', 'success')
        return redirect(url_for('prediction'))
    return render_template('prediction.html', businesses=businesses, prediction=prediction_result)

@app.route('/sentiment', methods=['GET', 'POST'])
def sentiment():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    sentiment_result = None
    if request.method == 'POST':
        text = request.form.get('text')
        if text:
            sentiment_result = sentiment_analyzer.analyze(text)
    return render_template('sentiment.html', sentiment_result=sentiment_result)

@app.route('/admin')
def admin():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = User.query.get(session['user_id'])
    if not user.is_admin:
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    users = User.query.all()
    businesses = Business.query.all()
    campaigns = Campaign.query.all()
    predictions = Prediction.query.all()
    return render_template('admin.html',
                           users=users,
                           businesses=businesses,
                           campaigns=campaigns,
                           predictions=predictions)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out', 'success')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
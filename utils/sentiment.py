from textblob import TextBlob
import re

class SentimentAnalyzer:
    def __init__(self):
        self.sentiment_keywords = {
            'positive': ['great', 'amazing', 'excellent', 'wonderful', 'fantastic',
                         'awesome', 'good', 'perfect', 'beautiful', 'love',
                         'happy', 'satisfied', 'pleased', 'delighted', 'impressed',
                         'recommend', 'best', 'outstanding', 'superb', 'fabulous'],
            'negative': ['bad', 'poor', 'terrible', 'awful', 'horrible',
                         'disappointed', 'frustrated', 'angry', 'upset', 'annoyed',
                         'useless', 'worst', 'waste', 'problem', 'issue',
                         'hate', 'dislike', 'unhappy', 'unsatisfied', 'regret']
        }

    def analyze(self, text):
        if not text:
            return None
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        if polarity > 0.1:
            sentiment = 'positive'
        elif polarity < -0.1:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        keyword_sentiment = self.analyze_keywords(text)
        confidence = min(abs(polarity) * 2, 1.0)
        return {
            'sentiment': sentiment,
            'polarity': polarity,
            'subjectivity': subjectivity,
            'confidence': confidence,
            'keyword_sentiment': keyword_sentiment,
            'score': {
                'positive_score': self.calculate_positive_score(text),
                'negative_score': self.calculate_negative_score(text),
                'neutral_score': self.calculate_neutral_score(text)
            }
        }

    def analyze_keywords(self, text):
        text_lower = text.lower()
        words = re.findall(r'\w+', text_lower)
        pos = sum(1 for w in words if w in self.sentiment_keywords['positive'])
        neg = sum(1 for w in words if w in self.sentiment_keywords['negative'])
        total = pos + neg
        if total > 0:
            sentiment = 'positive' if pos > neg else 'negative'
            ratio = pos / total
        else:
            sentiment = 'neutral'
            ratio = 0.5
        return {'sentiment': sentiment, 'positive_keywords': pos, 'negative_keywords': neg, 'ratio': ratio}

    def calculate_positive_score(self, text):
        words = re.findall(r'\w+', text.lower())
        pos = sum(1 for w in words if w in self.sentiment_keywords['positive'])
        return min(pos / 10, 1.0)

    def calculate_negative_score(self, text):
        words = re.findall(r'\w+', text.lower())
        neg = sum(1 for w in words if w in self.sentiment_keywords['negative'])
        return min(neg / 10, 1.0)

    def calculate_neutral_score(self, text):
        pos = self.calculate_positive_score(text)
        neg = self.calculate_negative_score(text)
        return max(0, 1.0 - pos - neg)
import re
import random

class PersonaGenerator:
    def __init__(self):
        self.age_groups = ['18-25', '26-35', '36-45', '46-55', '55+']
        self.income_levels = ['Low', 'Medium-Low', 'Medium', 'Medium-High', 'High']
        self.education_levels = ['High School', "Bachelor's", "Master's", 'PhD']

    def generate_persona(self, target_audience_description):
        if not target_audience_description:
            return None
        age = self.extract_age_range(target_audience_description)
        income = self.extract_income_level(target_audience_description)
        edu = self.extract_education_level(target_audience_description)
        interests = self.extract_interests(target_audience_description)
        pain_points = self.extract_pain_points(target_audience_description)
        name = self.generate_persona_name(age)
        return {
            'name': name,
            'age_range': age,
            'income_level': income,
            'education': edu,
            'interests': interests,
            'pain_points': pain_points,
            'description': f"{name} is a {age} year old {edu} with {income} income. "
                           f"They are interested in {', '.join(interests[:3])} and face challenges with "
                           f"{', '.join(pain_points[:2])}.",
            'marketing_approach': self.generate_marketing_approach(age, interests, pain_points)
        }

    def extract_age_range(self, text):
        patterns = [(r'young|teen', '18-25'), (r'mid-20s|late 20s|early 30s', '26-35'),
                    (r'late 30s|mid 30s|early 40s', '36-45'), (r'mid 40s|late 40s|early 50s', '46-55'),
                    (r'senior|retiree|older', '55+')]
        text_lower = text.lower()
        for pat, age in patterns:
            if re.search(pat, text_lower):
                return age
        return '26-35'

    def extract_income_level(self, text):
        patterns = [(r'low income|budget|limited', 'Low'),
                    (r'medium-low|moderate', 'Medium-Low'),
                    (r'middle class|medium income', 'Medium'),
                    (r'high income|professional|executive', 'Medium-High'),
                    (r'wealthy|affluent|high net worth', 'High')]
        text_lower = text.lower()
        for pat, inc in patterns:
            if re.search(pat, text_lower):
                return inc
        return 'Medium'

    def extract_education_level(self, text):
        patterns = [(r'high school|basic education', 'High School'),
                    (r'bachelor|undergraduate|college', "Bachelor's"),
                    (r'master|graduate|postgraduate', "Master's"),
                    (r'phd|doctor|professor|academic', 'PhD')]
        text_lower = text.lower()
        for pat, edu in patterns:
            if re.search(pat, text_lower):
                return edu
        return "Bachelor's"

    def extract_interests(self, text):
        common = ['technology', 'fashion', 'fitness', 'travel', 'music', 'art', 'food', 'sports',
                  'gaming', 'books', 'photography', 'gardening', 'cooking', 'DIY', 'health',
                  'finance', 'education', 'career', 'family', 'social']
        text_lower = text.lower()
        interests = [i.title() for i in common if i in text_lower]
        return interests[:5] if interests else ['Technology', 'Social Media', 'Entertainment']

    def extract_pain_points(self, text):
        patterns = [(r'time|busy|limited time', 'Lack of time'),
                    (r'budget|cost|expensive', 'Budget constraints'),
                    (r'complex|difficult|confusing', 'Complexity'),
                    (r'competition|competing|rival', 'High competition'),
                    (r'quality|poor|low quality', 'Quality concerns'),
                    (r'service|customer service', 'Poor customer service'),
                    (r'technology|tech|digital', 'Technology adoption'),
                    (r'marketing|promotion|advertising', 'Marketing effectiveness')]
        text_lower = text.lower()
        points = []
        for pat, point in patterns:
            if re.search(pat, text_lower):
                points.append(point)
        return points[:4] if points else ['Finding the right solution', 'Managing costs effectively']

    def generate_persona_name(self, age_range):
        names = {
            '18-25': ['Alex', 'Taylor', 'Jordan', 'Morgan', 'Casey'],
            '26-35': ['Jessica', 'Michael', 'Sarah', 'David', 'Emily'],
            '36-45': ['Jennifer', 'Robert', 'Lisa', 'James', 'Michelle'],
            '46-55': ['Susan', 'John', 'Karen', 'William', 'Nancy'],
            '55+': ['Thomas', 'Patricia', 'Charles', 'Barbara', 'Margaret']
        }
        return random.choice(names.get(age_range, ['Jane', 'John']))

    def generate_marketing_approach(self, age_range, interests, pain_points):
        approach = []
        if age_range in ['18-25', '26-35']:
            approach.append("Focus on social media and digital marketing")
            approach.append("Use influencer marketing and user-generated content")
        elif age_range in ['36-45', '46-55']:
            approach.append("Balance digital and traditional marketing")
            approach.append("Emphasize value and reliability")
        else:
            approach.append("Use direct marketing and personal relationships")
            approach.append("Focus on trust and reputation")
        if 'Technology' in interests:
            approach.append("Highlight technological features")
        if 'Budget constraints' in pain_points:
            approach.append("Offer flexible pricing")
        return approach[:5]
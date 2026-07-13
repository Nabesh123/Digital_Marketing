import re
from collections import Counter
from textblob import TextBlob
import nltk
from nltk.corpus import stopwords
import string

class SEOAnalyzer:
    def __init__(self):
        try:
            nltk.download('stopwords', quiet=True)
            nltk.download('punkt', quiet=True)
        except:
            pass
        self.stop_words = set(stopwords.words('english'))

    def analyze_content(self, content):
        if not content:
            return None
        word_count = len(content.split())
        char_count = len(content)
        sentence_count = len(content.split('.'))
        readability = self.calculate_readability(content)
        keyword_density = self.calculate_keyword_density(content)
        headings = self.analyze_headings(content)
        links = self.analyze_links(content)
        meta = self.analyze_meta_description(content)
        return {
            'word_count': word_count,
            'char_count': char_count,
            'sentence_count': sentence_count,
            'readability_score': readability,
            'keyword_density': keyword_density,
            'headings': headings,
            'links': links,
            'meta_description': meta,
            'suggestions': self.generate_suggestions(word_count, readability, headings)
        }

    def calculate_readability(self, text):
        words = text.split()
        sentences = text.split('.')
        syllables = sum(self.count_syllables(word) for word in words)
        if len(words) == 0 or len(sentences) == 0:
            return 0
        score = 206.835 - 1.015 * (len(words) / len(sentences)) - 84.6 * (syllables / len(words))
        return max(0, min(100, score))

    def count_syllables(self, word):
        word = word.lower().strip()
        count = 0
        vowels = 'aeiouy'
        if word[0] in vowels:
            count += 1
        for index in range(1, len(word)):
            if word[index] in vowels and word[index-1] not in vowels:
                count += 1
        if word.endswith('e'):
            count -= 1
        if count == 0:
            count += 1
        return count

    def calculate_keyword_density(self, text):
        words = re.findall(r'\w+', text.lower())
        total = len(words)
        word_freq = Counter(words)
        common = []
        for word, count in word_freq.most_common(10):
            if word not in self.stop_words and len(word) > 2:
                density = (count / total) * 100 if total > 0 else 0
                common.append({'keyword': word, 'count': count, 'density': round(density, 2)})
        return common

    def analyze_headings(self, content):
        h1 = re.findall(r'<h1>(.*?)</h1>', content, re.IGNORECASE)
        h2 = re.findall(r'<h2>(.*?)</h2>', content, re.IGNORECASE)
        h3 = re.findall(r'<h3>(.*?)</h3>', content, re.IGNORECASE)
        return {'h1_count': len(h1), 'h2_count': len(h2), 'h3_count': len(h3), 'has_h1': len(h1) > 0}

    def analyze_links(self, content):
        links = re.findall(r'<a\s+(?:[^>]*?\s+)?href="([^"]*)"', content, re.IGNORECASE)
        internal = [l for l in links if not l.startswith('http')]
        external = [l for l in links if l.startswith('http')]
        return {'total_links': len(links), 'internal_links': len(internal), 'external_links': len(external)}

    def analyze_meta_description(self, content):
        meta = re.findall(r'<meta\s+name="description"\s+content="([^"]*)"', content, re.IGNORECASE)
        if meta:
            desc = meta[0]
            return {'present': True, 'length': len(desc), 'content': desc, 'optimal_length': 150 <= len(desc) <= 160}
        return {'present': False}

    def generate_suggestions(self, word_count, readability, headings):
        suggestions = []
        if word_count < 300:
            suggestions.append("Increase word count to at least 300 words")
        if readability < 60:
            suggestions.append("Simplify language for better readability")
        elif readability > 80:
            suggestions.append("Add more depth to content")
        if not headings.get('has_h1', False):
            suggestions.append("Add an H1 heading")
        if headings.get('h2_count', 0) < 2:
            suggestions.append("Add more H2 subheadings")
        return suggestions

    def extract_keywords(self, content):
        words = re.findall(r'\w+', content.lower())
        word_freq = Counter(words)
        keywords = {}
        for word, count in word_freq.items():
            if word not in self.stop_words and len(word) > 2:
                keywords[word] = count
        sorted_kw = sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:20]
        return [{'keyword': k, 'count': v} for k, v in sorted_kw]
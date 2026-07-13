import random

class ContentGenerator:
    def __init__(self):
        self.content_templates = {
            'blog_post': {
                'template': """
# {title}

## Introduction
{introduction}

## Main Points
{main_points}

## Conclusion
{conclusion}

## Call to Action
{call_to_action}
""",
                'templates': [
                    "The Ultimate Guide to {topic}",
                    "5 Reasons Why {topic} Matters",
                    "Mastering {topic}: Tips and Tricks",
                    "How {topic} Is Changing the Industry",
                    "Unlocking the Power of {topic}"
                ]
            },
            'social_media_post': {
                'template': """
{hook}

{content}

{hashtags}
""",
                'templates': [
                    "Excited to share our latest insights on {topic}!",
                    "What's your take on {topic}? Let us know!",
                    "The future of {topic} is here!",
                    "💡 {topic} Tip: {tip}",
                    "Why {topic} should be on your radar..."
                ]
            },
            'email_newsletter': {
                'template': """
Subject: {subject_line}

Hey {name},

{greeting}

{body}

{call_to_action}

Best,
{signature}
""",
                'templates': [
                    "Your weekly update on {topic}",
                    "Unlocking the secrets of {topic}",
                    "Are you ready for {topic}?",
                    "The {topic} revolution is here",
                    "Everything you need to know about {topic}"
                ]
            }
        }

    def generate_content(self, content_type, topic, tone='professional', keywords=None):
        if content_type not in self.content_templates:
            return None
        template_data = self.content_templates[content_type]
        title_template = random.choice(template_data['templates'])
        if content_type == 'blog_post':
            return self.generate_blog_post(topic, tone, title_template, keywords)
        elif content_type == 'social_media_post':
            return self.generate_social_media_post(topic, tone, title_template, keywords)
        elif content_type == 'email_newsletter':
            return self.generate_email_newsletter(topic, tone, title_template, keywords)
        return None

    def generate_blog_post(self, topic, tone, title_template, keywords):
        title = title_template.format(topic=topic)
        if keywords:
            points = [f"Learn about {k} and its impact on {topic}" for k in keywords[:3]]
        else:
            points = [
                f"Understanding the basics of {topic}",
                f"The importance of {topic} in today's market",
                f"Strategies for implementing {topic} effectively",
                f"Measuring the success of {topic} initiatives"
            ]
        introduction = f"In today's fast-paced digital landscape, {topic} has become increasingly important for businesses looking to stay competitive."
        main_points = "\n".join([f"### {i+1}. {point}\n" for i, point in enumerate(points)])
        conclusion = f"As we've seen, {topic} offers numerous opportunities for growth and innovation."
        call_to_action = f"Ready to start your {topic} journey? Get in touch with our team today!"
        return {
            'title': title,
            'content': self.content_templates['blog_post']['template'].format(
                title=title, introduction=introduction, main_points=main_points,
                conclusion=conclusion, call_to_action=call_to_action
            ),
            'meta_description': f"Discover how {topic} can transform your business.",
            'tags': keywords or [topic],
            'word_count': len(introduction + main_points + conclusion)
        }

    def generate_social_media_post(self, topic, tone, title_template, keywords):
        tips = ["start early and stay consistent", "engage with your audience daily",
                "track your progress and adjust accordingly", "collaborate with industry experts",
                "provide value before asking for anything"]
        hook = title_template.format(topic=topic)
        if "{tip}" in hook:
            hook = hook.format(tip=random.choice(tips))
        content = f"Here's why {topic} is the talk of the town. "
        if keywords:
            content += f"Learn about {', '.join(keywords[:3])} and how they relate to {topic}."
        else:
            content += f"Stay ahead of the curve and embrace {topic} today!"
        hashtags = "#" + topic.replace(" ", "").title()
        if keywords:
            for k in keywords[:2]:
                hashtags += f" #{k.replace(' ', '').title()}"
        return {
            'content': self.content_templates['social_media_post']['template'].format(
                hook=hook, content=content, hashtags=hashtags
            ),
            'hook': hook,
            'hashtags': hashtags,
            'platforms': ['Twitter', 'LinkedIn', 'Facebook', 'Instagram'],
            'best_time': self.suggest_best_time()
        }

    def generate_email_newsletter(self, topic, tone, title_template, keywords):
        subject_line = title_template.format(topic=topic)
        greeting = f"I hope this email finds you well. I wanted to share some exciting insights about {topic}."
        body = f"Recently, we've seen significant developments in {topic} that are transforming how businesses operate. "
        if keywords:
            body += f"Key areas to focus on include {', '.join(keywords[:3])}. "
        else:
            body += f"Understanding the trends in {topic} is crucial for staying competitive."
        call_to_action = f"Want to learn more about {topic}? Schedule a consultation with our team today!"
        return {
            'subject': subject_line,
            'content': self.content_templates['email_newsletter']['template'].format(
                subject_line=subject_line, name="[Recipient Name]",
                greeting=greeting, body=body, call_to_action=call_to_action,
                signature="The Marketing Team"
            ),
            'subject_line': subject_line,
            'preview_text': f"Learn about the latest trends in {topic}",
            'best_time_to_send': 'Tuesday or Thursday at 10:00 AM'
        }

    def suggest_best_time(self):
        return random.choice(['9:00 AM', '11:00 AM', '1:00 PM', '3:00 PM'])
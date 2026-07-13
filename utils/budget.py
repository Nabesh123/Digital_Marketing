class BudgetOptimizer:
    def __init__(self):
        self.channel_weights = {
            'social_media': 0.25,
            'email': 0.15,
            'ppc': 0.30,
            'content': 0.20,
            'seo': 0.10
        }

    def optimize_budget(self, total_budget, channels):
        if not total_budget or not channels:
            return None
        available = {}
        for ch in channels:
            ch = ch.lower().replace(' ', '_')
            if ch in self.channel_weights:
                available[ch] = self.channel_weights[ch]
        if not available:
            return None
        total_weight = sum(available.values())
        normalized = {k: v/total_weight for k, v in available.items()}
        allocation = {k: round(total_budget * v, 2) for k, v in normalized.items()}
        recommendations = self.generate_recommendations(allocation)
        return {
            'total_budget': total_budget,
            'allocation': allocation,
            'recommendations': recommendations
        }

    def generate_recommendations(self, allocation):
        recs = []
        if allocation:
            channels = list(allocation.keys())
            amounts = list(allocation.values())
            max_ch = channels[amounts.index(max(amounts))]
            min_ch = channels[amounts.index(min(amounts))]
            recs.append(f"Consider increasing budget for {min_ch.replace('_', ' ').title()}")
            recs.append(f"Monitor {max_ch.replace('_', ' ').title()} for ROI")
        recs.append("Track performance metrics for each channel")
        recs.append("A/B test different campaign strategies")
        return recs
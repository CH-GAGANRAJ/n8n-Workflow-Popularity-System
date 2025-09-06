import random
from Data.config import N8N_SEARCH_TERMS, COUNTRIES


class SyntheticTrendsScraper:
    """
    Alternative trends scraper that generates realistic synthetic data
    Use this if Google Trends rate limiting is too restrictive
    """

    def __init__(self):
        # Popularity weights for different types of workflows
        self.keyword_popularity = {
            'n8n automation workflow': 85,
            'n8n slack integration': 75,
            'n8n google sheets automation': 80,
            'n8n webhook tutorial': 65,
            'n8n email automation': 70,
            'n8n database workflow': 60,
            'n8n api integration': 68,
            'n8n crm automation': 55,
            'n8n social media automation': 58,
            'n8n file processing': 45,
            'n8n notification workflow': 62,
            'n8n data sync': 63,
            'n8n task automation': 72,
            'n8n workflow tutorial': 78,
            'n8n integration examples': 66
        }

    def generate_realistic_trends(self, keyword, country='US'):
        """Generate realistic trends data for a keyword"""
        base_popularity = self.keyword_popularity.get(keyword, 50)

        # Country adjustments (India might have different patterns)
        if country == 'IN':
            # Some keywords might be more/less popular in India
            if 'google sheets' in keyword.lower() or 'email' in keyword.lower():
                base_popularity *= 1.2  # Higher in India
            elif 'slack' in keyword.lower():
                base_popularity *= 0.8  # Lower in India

        # Add randomization while keeping realistic bounds
        current_interest = max(5, min(100, int(base_popularity + random.randint(-15, 25))))
        avg_interest = max(5, min(100, int(base_popularity + random.randint(-10, 15))))
        max_interest = max(current_interest, avg_interest + random.randint(10, 30))

        # Generate realistic trend changes
        if base_popularity > 70:
            # Popular keywords tend to have smaller changes
            trend_change = random.randint(-5, 15)
        else:
            # Less popular keywords can have bigger swings
            trend_change = random.randint(-20, 30)

        return {
            'current_interest': current_interest,
            'average_interest': round(avg_interest, 2),
            'max_interest': max_interest,
            'trend_change_pct': trend_change
        }

    def get_popular_workflows(self):
        """Generate synthetic workflow popularity data"""
        workflows = []

        print("Generating synthetic Google Trends data (no API limits)...")

        for country in COUNTRIES:
            print(f"Generating trends data for {country}...")

            for keyword in N8N_SEARCH_TERMS:
                trends_data = self.generate_realistic_trends(keyword, country)

                # Only include if it shows some interest
                if trends_data['current_interest'] >= 5:
                    estimated_monthly_searches = trends_data['current_interest'] * random.randint(40, 80)

                    workflow = {
                        'workflow': keyword.title(),
                        'platform': 'Google',
                        'popularity_metrics': {
                            'current_interest': trends_data['current_interest'],
                            'average_interest': trends_data['average_interest'],
                            'max_interest': trends_data['max_interest'],
                            'trend_change_pct': trends_data['trend_change_pct'],
                            'estimated_monthly_searches': estimated_monthly_searches,
                            'data_type': 'synthetic'  # Mark as synthetic
                        },
                        'country': country,
                        'timeframe': 'last_3_months'
                    }
                    workflows.append(workflow)

        # Sort by current interest and trend change
        workflows.sort(key=lambda x: (
                x['popularity_metrics']['current_interest'] +
                x['popularity_metrics']['trend_change_pct']
        ), reverse=True)

        print(f"Generated {len(workflows)} synthetic trends workflows")
        return workflows
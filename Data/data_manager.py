import json
import os
from datetime import datetime

from Data.scrapers.synthetic_trends_scraper import SyntheticTrendsScraper
from scrapers.youtube_scraper import YouTubeScraper
from scrapers.forum_scraper import ForumScraper
from dotenv import load_dotenv

load_dotenv()
class DataManager:
    def __init__(self):
        self.use_synthetic_trends = os.getenv('USE_SYNTHETIC_TRENDS')
        self.data_file = 'data/workflows.json'
        self.ensure_data_directory()

    def ensure_data_directory(self):
        """Create data directory if it doesn't exist"""
        os.makedirs('data', exist_ok=True)

    def fetch_all_data(self):
        """Fetch data from all sources"""
        all_workflows = []

        print("Starting data collection...")

        # YouTube data
        try:
            youtube_scraper = YouTubeScraper()
            youtube_workflows = youtube_scraper.get_popular_workflows()
            all_workflows.extend(youtube_workflows)
            print(f"Collected {len(youtube_workflows)} YouTube workflows")
        except Exception as e:
            print(f"Error collecting YouTube data: {e}")

        # Forum data
        try:
            forum_scraper = ForumScraper()
            forum_workflows = forum_scraper.get_popular_workflows()
            all_workflows.extend(forum_workflows)
            print(f"Collected {len(forum_workflows)} Forum workflows")
        except Exception as e:
            print(f"Error collecting Forum data: {e}")

        # Google Trends data
        try:
            if self.use_synthetic_trends:
                print("Using synthetic trends data to avoid rate limits...")
                trends_scraper = SyntheticTrendsScraper()
            else:
                trends_scraper = TrendsScraper()

            trends_workflows = trends_scraper.get_popular_workflows()
            all_workflows.extend(trends_workflows)
            print(f"Collected {len(trends_workflows)} Trends workflows")
        except Exception as e:
            print(f"Error collecting Trends data: {e}")
            print("Consider using synthetic trends data to avoid rate limits.")

        print(f"Total workflows collected: {len(all_workflows)}")
        return all_workflows

    def save_data(self, workflows):
        """Save workflows data to JSON file"""
        data = {
            'workflows': workflows,
            'last_updated': datetime.now().isoformat(),
            'total_count': len(workflows)
        }

        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"Data saved to {self.data_file}")
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_data(self):
        """Load workflows data from JSON file"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            print("No existing data file found. Fetching new data...")
            return None
        except Exception as e:
            print(f"Error loading data: {e}")
            return None

    def update_data(self):
        """Update all workflow data"""
        print("Updating workflow data...")
        workflows = self.fetch_all_data()
        self.save_data(workflows)
        return workflows

    def get_workflows_by_platform(self, platform=None):
        """Get workflows filtered by platform"""
        data = self.load_data()
        if not data:
            return []

        workflows = data['workflows']

        if platform:
            workflows = [w for w in workflows if w['platform'].lower() == platform.lower()]

        return workflows

    def get_workflows_by_country(self, country=None):
        """Get workflows filtered by country"""
        data = self.load_data()
        if not data:
            return []

        workflows = data['workflows']

        if country:
            workflows = [w for w in workflows if w['country'].upper() == country.upper()]

        return workflows

    def get_top_workflows(self, limit=50):
        """Get top workflows across all platforms"""
        data = self.load_data()
        if not data:
            return []

        workflows = data['workflows']

        # Sort by different metrics based on platform
        def get_sort_key(workflow):
            platform = workflow['platform']
            metrics = workflow['popularity_metrics']

            if platform == 'YouTube':
                return metrics.get('views', 0)
            elif platform == 'Forum':
                return metrics.get('engagement_score', 0)
            elif platform == 'Google':
                return metrics.get('current_interest', 0)

            return 0

        workflows.sort(key=get_sort_key, reverse=True)
        return workflows[:limit]

    def get_stats(self):
        """Get summary statistics"""
        data = self.load_data()
        if not data:
            return {
                'total_workflows': 0,
                'platforms': {},
                'countries': {},
                'last_updated': 'Never'
            }

        workflows = data['workflows']

        # Platform breakdown
        platform_counts = {}
        country_counts = {}

        for workflow in workflows:
            platform = workflow['platform']
            country = workflow['country']

            platform_counts[platform] = platform_counts.get(platform, 0) + 1
            country_counts[country] = country_counts.get(country, 0) + 1

        return {
            'total_workflows': len(workflows),
            'platforms': platform_counts,
            'countries': country_counts,
            'last_updated': data.get('last_updated', 'Unknown')
        }
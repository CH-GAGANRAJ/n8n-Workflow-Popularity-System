import requests
import json
from Data.config import N8N_FORUM_URL, COUNTRIES


class ForumScraper:
    def __init__(self):
        self.base_url = N8N_FORUM_URL

    def get_latest_topics(self, page=0):
        """Get latest topics from n8n forum"""
        url = f"{self.base_url}/latest.json"
        params = {'page': page}

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching forum topics: {e}")
            return None

    def get_category_topics(self, category_id, page=0):
        """Get topics from a specific category"""
        url = f"{self.base_url}/c/{category_id}.json"
        params = {'page': page}

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching category {category_id}: {e}")
            return None

    def get_topic_details(self, topic_id):
        """Get detailed information about a specific topic"""
        url = f"{self.base_url}/t/{topic_id}.json"

        try:
            response = requests.get(url, params={'include_raw': 'true'})
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching topic {topic_id}: {e}")
            return None

    def is_workflow_related(self, title, content=""):
        """Check if a topic is workflow-related"""
        workflow_keywords = [
            'workflow', 'automation', 'integrate', 'connection', 'node',
            'api', 'webhook', 'trigger', 'schedule', 'sync', 'export',
            'import', 'notify', 'alert', 'process', 'transform', 'filter'
        ]

        text = (title + " " + content).lower()
        return any(keyword in text for keyword in workflow_keywords)

    def get_popular_workflows(self):
        """Get popular workflow-related topics from the forum"""
        workflows = []

        print("Fetching forum data...")

        # Get topics from multiple pages
        for page in range(5):  # Fetch first 5 pages
            data = self.get_latest_topics(page)
            if not data or 'topic_list' not in data:
                continue

            topics = data['topic_list']['topics']

            for topic in topics:
                title = topic.get('title', '')

                # Filter for workflow-related topics
                if self.is_workflow_related(title):
                    views = topic.get('views', 0)
                    replies = topic.get('reply_count', 0)
                    likes = topic.get('like_count', 0)

                    # Calculate engagement score
                    engagement_score = (replies * 2) + likes + (views / 100)

                    # Add for both countries (forum doesn't have country-specific data)
                    for country in COUNTRIES:
                        workflow = {
                            'workflow': title,
                            'platform': 'Forum',
                            'popularity_metrics': {
                                'views': views,
                                'replies': replies,
                                'likes': likes,
                                'engagement_score': round(engagement_score, 2),
                                'reply_to_view_ratio': round(replies / views if views > 0 else 0, 4),
                                'like_to_view_ratio': round(likes / views if views > 0 else 0, 4)
                            },
                            'country': country,
                            'topic_id': topic.get('id')
                        }
                        workflows.append(workflow)

        # Remove duplicates and sort by engagement score
        seen_titles = set()
        unique_workflows = []
        for workflow in workflows:
            title = workflow['workflow']
            if title not in seen_titles:
                seen_titles.add(title)
                unique_workflows.append(workflow)

        unique_workflows.sort(key=lambda x: x['popularity_metrics']['engagement_score'], reverse=True)
        return unique_workflows[:20]  # Return top 20 forum workflows
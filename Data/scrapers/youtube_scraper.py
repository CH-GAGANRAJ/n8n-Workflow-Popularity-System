import requests
import json
from Data.config import YOUTUBE_API_KEY, N8N_SEARCH_TERMS, COUNTRIES


class YouTubeScraper:
    def __init__(self):
        self.api_key = YOUTUBE_API_KEY
        self.base_url = "https://www.googleapis.com/youtube/v3"

    def search_videos(self, query, country='US', max_results=10):
        """Search for YouTube videos related to n8n workflows"""
        if not self.api_key:
            print("Warning: YouTube API key not configured")
            return []

        search_url = f"{self.base_url}/search"
        params = {
            'part': 'snippet',
            'q': query,
            'type': 'video',
            'maxResults': max_results,
            'regionCode': country,
            'order': 'relevance',
            'key': self.api_key
        }

        try:
            response = requests.get(search_url, params=params)
            response.raise_for_status()
            return response.json().get('items', [])
        except Exception as e:
            print(f"Error searching YouTube for '{query}': {e}")
            return []

    def get_video_stats(self, video_ids):
        """Get detailed statistics for videos"""
        if not video_ids or not self.api_key:
            return {}

        stats_url = f"{self.base_url}/videos"
        params = {
            'part': 'statistics,snippet',
            'id': ','.join(video_ids),
            'key': self.api_key
        }

        try:
            response = requests.get(stats_url, params=params)
            response.raise_for_status()
            data = response.json()

            stats = {}
            for item in data.get('items', []):
                video_id = item['id']
                statistics = item.get('statistics', {})
                stats[video_id] = {
                    'title': item['snippet']['title'],
                    'views': int(statistics.get('viewCount', 0)),
                    'likes': int(statistics.get('likeCount', 0)),
                    'comments': int(statistics.get('commentCount', 0))
                }
            return stats
        except Exception as e:
            print(f"Error getting video stats: {e}")
            return {}

    def get_popular_workflows(self):
        """Get popular n8n workflows from YouTube"""
        workflows = []

        for country in COUNTRIES:
            print(f"Fetching YouTube data for {country}...")

            for search_term in N8N_SEARCH_TERMS:
                videos = self.search_videos(search_term, country, 5)

                if videos:
                    video_ids = [video['id']['videoId'] for video in videos if 'videoId' in video['id']]
                    stats = self.get_video_stats(video_ids)

                    for video in videos:
                        if 'videoId' in video['id']:
                            video_id = video['id']['videoId']
                            if video_id in stats:
                                stat_data = stats[video_id]
                                views = stat_data['views']
                                likes = stat_data['likes']
                                comments = stat_data['comments']

                                # Calculate engagement ratios
                                like_to_view_ratio = likes / views if views > 0 else 0
                                comment_to_view_ratio = comments / views if views > 0 else 0

                                workflow = {
                                    'workflow': stat_data['title'],
                                    'platform': 'YouTube',
                                    'popularity_metrics': {
                                        'views': views,
                                        'likes': likes,
                                        'comments': comments,
                                        'like_to_view_ratio': round(like_to_view_ratio, 4),
                                        'comment_to_view_ratio': round(comment_to_view_ratio, 4)
                                    },
                                    'country': country,
                                    'search_term': search_term
                                }
                                workflows.append(workflow)

        # Sort by views and return top workflows
        workflows.sort(key=lambda x: x['popularity_metrics']['views'], reverse=True)
        return workflows[:30]  # Return top 30 YouTube workflows
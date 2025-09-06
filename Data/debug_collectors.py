#!/usr/bin/env python3
"""
Debug script to test individual data collectors
Run this to see what each scraper is collecting
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.getcwd())

from Data.scrapers.youtube_scraper import YouTubeScraper
from Data.scrapers.forum_scraper import ForumScraper
from Data.scrapers.trends_scraper import TrendsScraper
from Data.scrapers.synthetic_trends_scraper import SyntheticTrendsScraper


def test_youtube():
    print("=" * 60)
    print("TESTING YOUTUBE SCRAPER")
    print("=" * 60)

    try:
        scraper = YouTubeScraper()
        workflows = scraper.get_popular_workflows()
        print(f"✅ YouTube: Collected {len(workflows)} workflows")

        if workflows:
            print("\nSample YouTube workflow:")
            sample = workflows[0]
            print(f"  Title: {sample['workflow']}")
            print(f"  Views: {sample['popularity_metrics']['views']:,}")
            print(f"  Likes: {sample['popularity_metrics']['likes']:,}")
            print(f"  Country: {sample['country']}")

        return workflows
    except Exception as e:
        print(f"❌ YouTube Error: {e}")
        return []


def test_forum():
    print("\n" + "=" * 60)
    print("TESTING FORUM SCRAPER")
    print("=" * 60)

    try:
        scraper = ForumScraper()
        workflows = scraper.get_popular_workflows()
        print(f"✅ Forum: Collected {len(workflows)} workflows")

        if workflows:
            print("\nSample Forum workflow:")
            sample = workflows[0]
            print(f"  Title: {sample['workflow']}")
            print(f"  Views: {sample['popularity_metrics']['views']:,}")
            print(f"  Replies: {sample['popularity_metrics']['replies']}")
            print(f"  Engagement Score: {sample['popularity_metrics']['engagement_score']}")
        else:
            print("⚠️  No forum workflows found. Testing raw data...")

            # Test raw forum data
            raw_data = scraper.get_latest_topics(0)
            if raw_data and 'topic_list' in raw_data:
                topics = raw_data['topic_list']['topics'][:5]
                print(f"Raw forum topics found: {len(topics)}")
                for topic in topics:
                    title = topic.get('title', '')
                    is_workflow = scraper.is_workflow_related(title)
                    print(f"  - '{title[:50]}...' | Workflow-related: {is_workflow}")

        return workflows
    except Exception as e:
        print(f"❌ Forum Error: {e}")
        return []


def test_trends():
    print("\n" + "=" * 60)
    print("TESTING GOOGLE TRENDS SCRAPER")
    print("=" * 60)

    try:
        scraper = TrendsScraper()
        workflows = scraper.get_popular_workflows()
        print(f"✅ Trends: Collected {len(workflows)} workflows")

        if workflows:
            print("\nSample Trends workflow:")
            sample = workflows[0]
            print(f"  Keyword: {sample['workflow']}")
            print(f"  Current Interest: {sample['popularity_metrics']['current_interest']}")
            print(f"  Trend Change: {sample['popularity_metrics']['trend_change_pct']}%")
            print(f"  Country: {sample['country']}")

            # Check for fallback data
            if 'note' in sample['popularity_metrics']:
                print(f"  Note: {sample['popularity_metrics']['note']}")

        return workflows
    except Exception as e:
        print(f"❌ Trends Error: {e}")
        return []


def test_synthetic_trends():
    print("\n" + "=" * 60)
    print("TESTING SYNTHETIC TRENDS SCRAPER")
    print("=" * 60)

    try:
        scraper = SyntheticTrendsScraper()
        workflows = scraper.get_popular_workflows()
        print(f"✅ Synthetic Trends: Generated {len(workflows)} workflows")

        if workflows:
            print("\nSample Synthetic Trends workflow:")
            sample = workflows[0]
            print(f"  Keyword: {sample['workflow']}")
            print(f"  Current Interest: {sample['popularity_metrics']['current_interest']}")
            print(f"  Trend Change: {sample['popularity_metrics']['trend_change_pct']}%")
            print(f"  Data Type: {sample['popularity_metrics']['data_type']}")

        return workflows
    except Exception as e:
        print(f"❌ Synthetic Trends Error: {e}")
        return []


def main():
    print("🔍 n8n Workflow Popularity System - Debug Mode")
    print("Testing individual data collectors...")

    # Test all scrapers
    youtube_data = test_youtube()
    forum_data = test_forum()
    trends_data = test_trends()
    synthetic_data = test_synthetic_trends()

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    total_workflows = len(youtube_data) + len(forum_data) + len(trends_data)

    print(f"📊 Total workflows collected: {total_workflows}")
    print(f"   - YouTube: {len(youtube_data)}")
    print(f"   - Forum: {len(forum_data)}")
    print(f"   - Google Trends: {len(trends_data)}")
    print(f"   - Synthetic Trends: {len(synthetic_data)} (available as backup)")

    if total_workflows >= 50:
        print("✅ SUCCESS: You have enough workflows for the assignment!")
    else:
        print("⚠️  You need more workflows. Consider:")
        print("   - Using synthetic trends: Set USE_SYNTHETIC_TRENDS=true in .env")
        print("   - Check YouTube API key is working")
        print("   - Forum data might need different filtering")

    print(f"\n💡 Recommendation:")
    if len(trends_data) == 0:
        print("   Set USE_SYNTHETIC_TRENDS=true in your .env file to avoid rate limits")
    else:
        print("   Your current setup is working well!")


if __name__ == '__main__':
    main()
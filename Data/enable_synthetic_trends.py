#!/usr/bin/env python3
"""
Enable synthetic trends and run full data collection
"""

import os
import sys


def update_env_file():
    """Update .env file to enable synthetic trends"""
    env_file = '.env'

    if not os.path.exists(env_file):
        print("❌ .env file not found!")
        return False

    # Read current content
    with open(env_file, 'r') as f:
        content = f.read()

    # Update or add USE_SYNTHETIC_TRENDS
    if 'USE_SYNTHETIC_TRENDS=' in content:
        # Replace existing value
        lines = content.split('\n')
        new_lines = []
        for line in lines:
            if line.strip().startswith('USE_SYNTHETIC_TRENDS='):
                new_lines.append('USE_SYNTHETIC_TRENDS=true')
                print("✅ Updated USE_SYNTHETIC_TRENDS=true")
            else:
                new_lines.append(line)
        content = '\n'.join(new_lines)
    else:
        # Add new setting
        content += '\n# Use synthetic trends to avoid Google rate limits\n'
        content += 'USE_SYNTHETIC_TRENDS=true\n'
        print("✅ Added USE_SYNTHETIC_TRENDS=true")

    # Write back
    with open(env_file, 'w') as f:
        f.write(content)

    return True


def test_full_collection():
    """Test full data collection with synthetic trends enabled"""
    print("\n🔄 Testing full data collection...")

    try:
        # Import after updating environment
        from data_manager import DataManager

        # Force use of synthetic trends
        data_manager = DataManager()
        workflows = data_manager.fetch_all_data()

        print(f"\n📊 RESULTS:")
        print(f"Total workflows collected: {len(workflows)}")

        # Break down by platform
        platforms = {}
        countries = {}

        for workflow in workflows:
            platform = workflow['platform']
            country = workflow['country']
            platforms[platform] = platforms.get(platform, 0) + 1
            countries[country] = countries.get(country, 0) + 1

        print(f"\nBy Platform:")
        for platform, count in platforms.items():
            print(f"   - {platform}: {count}")

        print(f"\nBy Country:")
        for country, count in countries.items():
            print(f"   - {country}: {count}")

        if len(workflows) >= 50:
            print("\n🎉 SUCCESS! You have enough workflows for the assignment!")

            # Save the data
            data_manager.save_data(workflows)
            print(f"💾 Data saved to {data_manager.data_file}")

            return True
        else:
            print(f"\n⚠️  Still need {50 - len(workflows)} more workflows")
            return False

    except Exception as e:
        print(f"❌ Error during collection: {e}")
        return False


def main():
    print("🚀 Enabling Synthetic Trends for n8n Workflow Popularity System")
    print("=" * 65)

    # Step 1: Update .env file
    if not update_env_file():
        return

    # Step 2: Test full collection
    if test_full_collection():
        print("\n✅ Setup Complete! Your system now has:")
        print("   📱 Real YouTube data (via API)")
        print("   💬 Real Forum data (via community.n8n.io)")
        print("   📈 Synthetic Trends data (realistic, no rate limits)")
        print("   🎯 50+ workflows total")

        print("\n🚀 Next Steps:")
        print("   1. Start your API server: python main.py")
        print("   2. Test the API: curl http://localhost:5000/workflows/top?limit=10")
        print("   3. View stats: curl http://localhost:5000/stats")

    else:
        print("\n❌ Setup failed. Please check the error messages above.")


if __name__ == '__main__':
    main()
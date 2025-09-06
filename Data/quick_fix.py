#!/usr/bin/env python3
"""
Quick fix script to enable synthetic trends and test the system
"""

import os


def update_env_file():
    """Update .env file to use synthetic trends"""
    env_file = '.env'

    if not os.path.exists(env_file):
        print("❌ .env file not found. Please run setup.py first.")
        return False

    # Read current content
    with open(env_file, 'r') as f:
        lines = f.readlines()

    # Update or add USE_SYNTHETIC_TRENDS
    updated = False
    new_lines = []

    for line in lines:
        if line.strip().startswith('USE_SYNTHETIC_TRENDS='):
            new_lines.append('USE_SYNTHETIC_TRENDS=true\n')
            updated = True
            print("✅ Updated USE_SYNTHETIC_TRENDS=true")
        else:
            new_lines.append(line)

    # If not found, add it
    if not updated:
        new_lines.append('\n# Use synthetic trends to avoid rate limits\n')
        new_lines.append('USE_SYNTHETIC_TRENDS=true\n')
        print("✅ Added USE_SYNTHETIC_TRENDS=true")

    # Write back
    with open(env_file, 'w') as f:
        f.writelines(new_lines)

    return True


def main():
    print("🔧 Quick Fix for n8n Workflow Popularity System")
    print("=" * 50)

    if update_env_file():
        print("\n🎯 Configuration updated successfully!")
        print("\nNow run one of these commands:")
        print("1. Test individual scrapers: python debug_collectors.py")
        print("2. Run full system: python main.py")
        print("3. Test API: python test_api.py")

        print("\n💡 This will:")
        print("   ✅ Use synthetic Google Trends data (no rate limits)")
        print("   ✅ Collect real YouTube data (with your API key)")
        print("   ✅ Collect real n8n Forum data")
        print("   ✅ Give you 50+ workflows total")


if __name__ == '__main__':
    main()
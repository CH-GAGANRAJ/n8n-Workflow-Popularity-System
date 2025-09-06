#!/usr/bin/env python3
"""
n8n Workflow Popularity System
Main application entry point with scheduler integration
"""

import sys
import signal
from flask import Flask
from data_manager import DataManager
from scheduler import DataScheduler
from config import API_HOST, API_PORT

# Import API routes
from api import app


def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    print("\nShutdown signal received. Exiting gracefully...")
    sys.exit(0)


def main():
    """Main application entry point"""
    # Set up signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    print("=" * 50)
    print("n8n Workflow Popularity System")
    print("=" * 50)

    # Initialize data manager
    data_manager = DataManager()  # Uses config automatically now

    # Check if data exists, if not, fetch initial data
    existing_data = data_manager.load_data()
    if not existing_data:
        print("No existing data found. Fetching initial data...")
        try:
            workflows = data_manager.update_data()
            print(f"Initial data collection completed: {len(workflows)} workflows collected.")
        except Exception as e:
            print(f"Warning: Initial data collection failed: {e}")
            print("API will start but may return empty results until data is collected.")
    else:
        print(f"Loaded existing data: {existing_data['total_count']} workflows")
        print(f"Last updated: {existing_data['last_updated']}")

    # Start the scheduler
    scheduler = DataScheduler()
    scheduler.start_scheduler()

    print(f"\nAPI Server starting on http://{API_HOST}:{API_PORT}")
    print("Available endpoints:")
    print("  GET  /                     - API information")
    print("  GET  /workflows            - Get all workflows")
    print("  GET  /workflows/top        - Get top workflows")
    print("  GET  /stats               - Get statistics")
    print("  POST /update              - Trigger data update")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 50)

    # Start the Flask API server
    try:
        app.run(host=API_HOST, port=API_PORT, debug=False, use_reloader=False)
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    except Exception as e:
        print(f"Server error: {e}")
    finally:
        print("Shutdown complete.")


if __name__ == '__main__':
    main()
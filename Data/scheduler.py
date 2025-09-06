import schedule
import time
import threading
from data_manager import DataManager
from config import UPDATE_FREQUENCY


class DataScheduler:
    def __init__(self):
        self.data_manager = DataManager()
        self.is_running = False

    def update_job(self):
        """Job function to update data"""
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Starting scheduled data update...")
        try:
            workflows = self.data_manager.update_data()
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Update completed. Collected {len(workflows)} workflows.")
        except Exception as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Update failed: {e}")

    def start_scheduler(self):
        """Start the scheduler in a separate thread"""
        if self.is_running:
            print("Scheduler is already running.")
            return

        # Schedule the job
        schedule.every(UPDATE_FREQUENCY).hours.do(self.update_job)

        # Also schedule for testing (every 5 minutes during development)
        # schedule.every(5).minutes.do(self.update_job)

        print(f"Scheduler started. Data will be updated every {UPDATE_FREQUENCY} hours.")

        self.is_running = True

        def run_scheduler():
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute

        scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        scheduler_thread.start()
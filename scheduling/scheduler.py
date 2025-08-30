import time
from datetime import datetime, timedelta

class MessageJob:
    def __init__(self, phone, text, media_path=None, caption=None, priority=1):
        self.phone = str(phone)
        self.text = text or ""
        self.media_path = media_path
        self.caption = caption
        self.priority = int(priority)
        self.scheduled_at = None  # filled by scheduler

    def __repr__(self):
        return f"<Job {self.phone} P{self.priority} at {self.scheduled_at}>"

class GreedyScheduler:
    """
    Greedy: sort by priority desc, then assign earliest feasible time with min gap.
    """
    def __init__(self, start_time=None, min_gap_seconds=30, daily_cap=400):
        self.start_time = start_time or datetime.now() + timedelta(seconds=20)
        self.min_gap = timedelta(seconds=min_gap_seconds)
        self.daily_cap = daily_cap

    def schedule(self, jobs):
        # Sort high priority first
        jobs = sorted(jobs, key=lambda j: (-j.priority, j.phone))
        t = self.start_time
        count_today = 0
        current_day = t.date()

        for j in jobs:
            if t.date() != current_day:
                current_day = t.date()
                count_today = 0
            if count_today >= self.daily_cap:
                # move to next day at 09:00
                next_day = datetime.combine(current_day, datetime.min.time()) + timedelta(days=1, hours=9)
                t = max(t, next_day)
                current_day = t.date()
                count_today = 0

            j.scheduled_at = t
            t = t + self.min_gap
            count_today += 1

        return jobs

    def run_blocking(self, jobs, sender_fn):
        """
        sender_fn(job) -> bool (success)
        """
        for j in jobs:
            # sleep until scheduled time
            now = datetime.now()
            if j.scheduled_at and j.scheduled_at > now:
                time.sleep((j.scheduled_at - now).total_seconds())
            sender_fn(j)

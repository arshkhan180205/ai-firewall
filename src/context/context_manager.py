import time
from collections import defaultdict, deque

class ContextManager:
    def __init__(self, rate_limit=12, window=60):
        """
        rate_limit: max requests allowed per user in the time window (seconds)
        window: time window in seconds
        """
        self.rate_limit = rate_limit
        self.window = window
        self.user_requests = defaultdict(lambda: deque())  # user_id -> list of timestamps

    def check_rate_limit(self, user_id):
        """
        Check if the user has exceeded the rate limit.
        Returns (allowed: bool, message: str)
        """
        now = time.time()
        # Remove timestamps older than the window
        while self.user_requests[user_id] and self.user_requests[user_id][0] < now - self.window:
            self.user_requests[user_id].popleft()
        if len(self.user_requests[user_id]) >= self.rate_limit:
            return False, "Rate limit exceeded. Try again later."
        self.user_requests[user_id].append(now)
        return True, "OK"

    def get_user_stats(self, user_id):
        """Optional: get current request count for a user"""
        now = time.time()
        while self.user_requests[user_id] and self.user_requests[user_id][0] < now - self.window:
            self.user_requests[user_id].popleft()
        return len(self.user_requests[user_id])

import time
from src.context.context_manager import ContextManager

def test_rate_limiting():
    cm = ContextManager(rate_limit=2, window=5)
    user = "test_user"
    # First two requests should be allowed
    assert cm.check_rate_limit(user)[0] == True
    assert cm.check_rate_limit(user)[0] == True
    # Third should be blocked
    assert cm.check_rate_limit(user)[0] == False
    # Wait for window to expire
    time.sleep(5)
    # Now should be allowed again
    assert cm.check_rate_limit(user)[0] == True

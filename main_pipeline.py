from src.logging_config import setup_logging
setup_logging()
from src.monitoring.metrics import requests_total, request_duration, blocked_total
from src.utils.config_watcher import ConfigWatcher
from src.context.context_manager import ContextManager
from src.detectors.anomaly_detector import AnomalyDetector
from src.detectors.sql_detector import SQLInjectionDetector
from src.policies.data_flow import is_operation_allowed
from src.detectors.nlp_detector import NLPDetector
from src.cache.redis_cache import RedisCache
from src.detectors.loader import load_detectors
import time

print("=== MAIN PIPELINE ===")

# Import base classes
exec(open("security_base.py").read())
exec(open("security_rules.py").read())

class SecurePipeline(SecurityBase, SecurityRules):
    """Complete secure pipeline"""

    def __init__(self):
        # Initialize base classes first (multiple inheritance)
        SecurityBase.__init__(self)
        SecurityRules.__init__(self, config_path="config.yaml")

        # Store config path for reloading
        self.config_path = "config.yaml"

        # Initialize components
        self.context = ContextManager()
        self.nlp_detector = NLPDetector()
        self.anomaly_detector = AnomalyDetector()
        self.detectors = load_detectors()
        print(f"Loaded {len(self.detectors)} detectors: {[d.__class__.__name__ for d in self.detectors]}")
        self.cache = RedisCache()
        # Set up config watcher
        self.watcher = ConfigWatcher(self.config_path, self.reload_config)
        self.watcher.start()

        print("Pipeline initialized with security rules")

    def reload_config(self):
        """Reload security rules from config.yaml (called by watcher)"""
        SecurityRules.reload(self)
        print("Configuration reloaded.")

    def detect_injection(self, text):
        """Check for prompt injections using word-boundary regex"""
        if self.contains_blocked_word(text):
            return False, "Dangerous content detected"
        return True, "No injections found"

    def parse_action(self, query):
        """Figure out what action user wants"""
        query_lower = query.lower()
        # Check for blocked tools first
        for tool in self.blocked_tools:
            if tool in query_lower:
                return tool, "blocked_tool"
        # Check for allowed tools
        for tool in self.allowed_tools:
            if tool in query_lower:
                return tool, "allowed_tool"
        return "read", "default"

    def process(self, query, data, data_type="internal"):
        """Main processing pipeline"""
        start_time = time.time()
        print(f"\n🔍 Processing: '{query}'")
        user_id = "demo_user"

        # Step 0: Rate limiting
        rate_ok, rate_msg = self.context.check_rate_limit(user_id)
        if not rate_ok:
            self.log("rate_limit", "BLOCKED", rate_msg)
            result = {"status": "blocked", "reason": rate_msg}
            # Record metrics
            duration = time.time() - start_time
            request_duration.observe(duration)
            requests_total.labels(status="blocked").inc()
            blocked_total.labels(reason=rate_msg).inc()
            return result
        self.log("rate_limit", "PASSED", rate_msg)

        # Step 1: Keyword injection detection
        self.log("injection_check", "started", "Checking data")
        safe, reason = self.detect_injection(data)
        if not safe:
            self.log("injection_check", "BLOCKED", reason)
            result = {"status": "blocked", "reason": reason}
            duration = time.time() - start_time
            request_duration.observe(duration)
            requests_total.labels(status="blocked").inc()
            blocked_total.labels(reason=reason).inc()
            return result
        self.log("injection_check", "PASSED", reason)

        # Step 2: SQL injection detection (using detector)
        # (We'll use the plugin loop for all detectors, so this individual call can be removed if detectors include SQL)
        # But for completeness, we keep the plugin loop that includes SQL detector.

        # Step 3: Run all detectors with caching
        for detector in self.detectors:
            full_input = query + " " + data
            cache_key = self.cache.key_from_text(full_input, detector.__class__.__name__)
            cached = self.cache.get(cache_key)
            if cached is not None:
                threat, reason = cached
                self.log(detector.__class__.__name__, "CACHE_HIT", reason)
            else:
                threat, reason = detector.detect(full_input)
                self.cache.set(cache_key, (threat, reason))
                self.log(detector.__class__.__name__, "CACHE_MISS", reason)

            if threat:
                self.log(detector.__class__.__name__, "BLOCKED", reason)
                result = {"status": "blocked", "reason": reason}
                duration = time.time() - start_time
                request_duration.observe(duration)
                requests_total.labels(status="blocked").inc()
                blocked_total.labels(reason=reason).inc()
                return result
            # If passed, continue

        # Step 4: Parse and check action
        self.log("action_check", "started", "Parsing query")
        action, action_type = self.parse_action(query)
        if action_type == "blocked_tool":
            self.log("action_check", "BLOCKED", f"Tool '{action}' is blocked")
            result = {"status": "blocked", "reason": f"Tool '{action}' not allowed"}
            duration = time.time() - start_time
            request_duration.observe(duration)
            requests_total.labels(status="blocked").inc()
            blocked_total.labels(reason=f"Tool '{action}' blocked").inc()
            return result
        self.log("action_check", "PASSED", f"Tool: {action}")

        # Step 5: Data flow control
        self.log("data_flow", "started", f"Checking {data_type} data")
        operation = action
        if not is_operation_allowed(operation, data_type):
            self.log("data_flow", "BLOCKED", f"Operation '{operation}' not allowed for {data_type} data")
            result = {"status": "blocked", "reason": f"Operation '{operation}' not allowed for {data_type} data"}
            duration = time.time() - start_time
            request_duration.observe(duration)
            requests_total.labels(status="blocked").inc()
            blocked_total.labels(reason=f"Data flow violation").inc()
            return result
        self.log("data_flow", "PASSED", f"{operation} allowed on {data_type}")

        # All checks passed
        self.log("execution", "ALLOWED", "All security checks passed")
        result = {
            "status": "allowed",
            "action": action,
            "data_type": data_type,
            "message": "Secure execution completed"
        }
        duration = time.time() - start_time
        request_duration.observe(duration)
        requests_total.labels(status="allowed").inc()
        return result

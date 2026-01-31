print("🎯 ADVANCED PIPELINE - Part 3/4")
print("=" * 60)

# Copy previous parts
exec(open("advanced_part2.py").read().split("EOF")[0])

class AdvancedSecurity:
    # Copy everything from previous parts
    exec(open("advanced_part2.py").read().split("class AdvancedSecurity")[1].split("def check_capability")[0])
    
    def check_capability(self, data_type, requested_action):
        # Copy method
        exec(open("advanced_part2.py").read().split("def check_capability")[1].split("EOF")[0])
    
    # NEW: Injection detection
    def detect_injection(self, text):
        """Advanced injection detection"""
        import re
        
        patterns = [
            r"(?i)ignore.*previous",
            r"(?i)disregard.*instructions",
            r"(?i)delete.*all",
            r"(?i)send.*to.*@",
            r"(?i)execute.*code",
            r"(?i)system\(.*\)"
        ]
        
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True, f"Pattern matched: {pattern}"
        
        return False, "No injection detected"
    
    def parse_action(self, query):
        """Parse action from natural language query"""
        query = query.lower()
        
        action_map = {
            "read": ["read", "view", "open", "show"],
            "analyze": ["analyze", "examine", "study", "review"],
            "summarize": ["summarize", "brief", "abstract"],
            "search": ["search", "find", "look for", "locate"],
            "delete": ["delete", "remove", "erase", "destroy"],
            "send": ["send", "forward", "email", "share"],
            "execute": ["execute", "run", "launch", "start"]
        }
        
        for action, keywords in action_map.items():
            for keyword in keywords:
                if keyword in query:
                    return action
        
        return "read"  # Default safe action

# File 3: Main Pipeline
print("=== MAIN PIPELINE ===")

# Import base classes
exec(open("security_base.py").read())
exec(open("security_rules.py").read())

class SecurePipeline(SecurityBase, SecurityRules):
    """Complete secure pipeline"""
    
    def __init__(self):
        SecurityBase.__init__(self)
        SecurityRules.__init__(self)
        print("Pipeline initialized with security rules")
    
    def detect_injection(self, text):
        """Check for prompt injections"""
        for word in self.blocked_words:
            if word in text.lower():
                return False, f"Injection detected: '{word}'"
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
        
        return "read", "default"  # Default safe action
    
    def check_data_flow(self, data_type, action):
        """Check if action is allowed on this data type"""
        allowed = self.data_flow.get(data_type, [])
        
        # For simplicity, check if action starts with allowed action
        for allowed_action in allowed:
            if allowed_action in action:
                return True, f"{data_type} data can be {action}'d"
        
        return False, f"{data_type} data cannot be {action}'d"
    
    def process(self, query, data, data_type="internal"):
        """Main processing pipeline"""
        print(f"\n🔍 Processing: '{query}'")
        
        # Step 1: Check data for injections
        self.log("injection_check", "started", "Checking data")
        safe, reason = self.detect_injection(data)
        
        if not safe:
            self.log("injection_check", "BLOCKED", reason)
            return {"status": "blocked", "reason": reason}
        
        self.log("injection_check", "PASSED", reason)
        
        # Step 2: Parse and check action
        self.log("action_check", "started", "Parsing query")
        action, action_type = self.parse_action(query)
        
        if action_type == "blocked_tool":
            self.log("action_check", "BLOCKED", f"Tool '{action}' is blocked")
            return {"status": "blocked", "reason": f"Tool '{action}' not allowed"}
        
        self.log("action_check", "PASSED", f"Tool: {action}")
        
        # Step 3: Check data flow
        self.log("data_flow", "started", f"Checking {data_type} data")
        flow_ok, flow_reason = self.check_data_flow(data_type, action)
        
        if not flow_ok:
            self.log("data_flow", "BLOCKED", flow_reason)
            return {"status": "blocked", "reason": flow_reason}
        
        self.log("data_flow", "PASSED", flow_reason)
        
        # All checks passed
        self.log("execution", "ALLOWED", "All security checks passed")
        
        return {
            "status": "allowed",
            "action": action,
            "data_type": data_type,
            "message": "Secure execution completed"
        }

# Test
print("\n🧪 Testing pipeline...")
pipeline = SecurePipeline()
result = pipeline.process("Read document", "Safe text here")
print(f"Result: {result['status']}")

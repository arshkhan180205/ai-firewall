print("🎯 ADVANCED PIPELINE - Part 2/4")
print("=" * 60)

# Copy Part 1
exec(open("advanced_part1.py").read().split("EOF")[0].split("print")[-1])

class AdvancedSecurity:
    # Copy constructor from Part 1
    exec(open("advanced_part1.py").read().split("class AdvancedSecurity")[1].split("def log")[0])
    
    def log(self, action, decision, reason):
        # Copy log method
        exec(open("advanced_part1.py").read().split("def log")[1].split("EOF")[0])
    
    # NEW: Add security check methods
    def check_control_flow(self, previous_action, current_action):
        """Ensure safe sequence of actions"""
        sequence = [previous_action, current_action]
        
        # Check blocked sequences
        for blocked in self.control_flow_rules["blocked_sequences"]:
            if sequence == blocked:
                return False, f"Dangerous sequence: {blocked}"
        
        return True, "Control flow OK"
    
    def check_capability(self, data_type, requested_action):
        """Check if data can be used for this action"""
        allowed_actions = self.capabilities.get(data_type, [])
        
        if requested_action in allowed_actions:
            return True, f"{data_type} data can be {requested_action}"
        else:
            return False, f"{data_type} data cannot be {requested_action}"

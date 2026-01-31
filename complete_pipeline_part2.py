print("🛡️  COMPLETE SECURE PIPELINE - Part 2")
print("=" * 50)

class PolicyEnforcer:
    def __init__(self):
        self.allow_list = ["read", "analyze", "summarize"]
        self.block_list = ["delete", "execute", "send"]
    
    def check(self, tool):
        if tool in self.block_list:
            return False, "Blocked"
        if tool in self.allow_list:
            return True, "Allowed"
        return False, "Unknown tool"

print("✓ Policy enforcer created")

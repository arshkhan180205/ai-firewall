print("=== STEP 3: ADDING POLICY ENFORCEMENT ===")

class PolicyEnforcer:
    """Enforces security policies"""
    
    def __init__(self):
        self.allow_list = ["read", "analyze", "summarize", "search"]
        self.block_list = ["delete", "execute", "send", "modify"]
        self.rate_limits = {}
    
    def check_tool(self, tool_name: str, user: str = "default") -> tuple:
        """Check if tool is allowed"""
        print(f"  Checking tool: {tool_name}")
        
        # Check block list
        if tool_name in self.block_list:
            return False, f"Tool '{tool_name}' is in block list"
        
        # Check allow list
        if tool_name not in self.allow_list:
            return False, f"Tool '{tool_name}' not in allow list"
        
        # Rate limiting
        if user not in self.rate_limits:
            self.rate_limits[user] = {}
        if tool_name not in self.rate_limits[user]:
            self.rate_limits[user][tool_name] = 0
        
        self.rate_limits[user][tool_name] += 1
        
        if self.rate_limits[user][tool_name] > 5:
            return False, f"Rate limit exceeded for {tool_name}"
        
        return True, "Allowed"

# Test
print("\nTesting Policy Enforcement:")
enforcer = PolicyEnforcer()

print("Check 'read':", enforcer.check_tool("read"))
print("Check 'delete':", enforcer.check_tool("delete"))
print("Check 'unknown':", enforcer.check_tool("unknown"))

# Test rate limiting
print("\nTesting rate limits:")
for i in range(7):
    allowed, reason = enforcer.check_tool("search")
    print(f"  Attempt {i+1}: {'✅' if allowed else '❌'} {reason}")

print("\n✅ Step 3 Complete: Policy enforcement added!")

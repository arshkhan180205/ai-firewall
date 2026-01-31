# SIMPLE SECURITY POLICIES - NO IMPORTS!

print("✅ Testing: Python3 works!")

class ToolPolicyManager:
    def __init__(self):
        print("✅ Policy Manager Created")
        
    def check_tool(self, tool_name):
        """Check if a tool is allowed"""
        allowed_tools = ["search", "read", "extract", "analyze"]
        
        if tool_name in allowed_tools:
            return True, f"Tool '{tool_name}' is allowed"
        else:
            return False, f"Tool '{tool_name}' is BLOCKED"

# Test function
def test_policies():
    print("🧪 Testing Security Policies...")
    manager = ToolPolicyManager()
    
    tests = ["search", "delete", "read", "hack"]
    
    for tool in tests:
        allowed, message = manager.check_tool(tool)
        status = "✅ ALLOWED" if allowed else "❌ BLOCKED"
        print(f"{status}: {message}")

# Run test if this file is executed directly
if __name__ == "__main__":
    test_policies()

print("🛡️  FINAL COMPLETE PIPELINE")
print("=" * 50)

# All code combined
class DataCapability:
    def __init__(self, source, confidentiality):
        self.source = source
        self.confidentiality = confidentiality
    
    def __str__(self):
        return f"Capability({self.source}, {self.confidentiality})"

class QuarantinedLLM:
    def safe_extract(self, data, instruction):
        dangerous = ["ignore", "delete", "hack", "malicious"]
        for word in dangerous:
            if word in data.lower():
                return f"BLOCKED: Contains '{word}'"
        return f"Extracted: {data[:20]}..."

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

class SecurePipeline:
    def __init__(self):
        self.llm = QuarantinedLLM()
        self.policy = PolicyEnforcer()
        self.logs = []
    
    def log(self, message):
        self.logs.append(message)
        print(f"  [LOG] {message}")
    
    def run(self, query, data):
        print(f"\n📋 Processing: {query}")
        
        # Step 1: Check data
        self.log("Checking data safety")
        result = self.llm.safe_extract(data, "extract")
        
        if "BLOCKED" in result:
            self.log(f"Blocked: {result}")
            return {"status": "blocked", "reason": result}
        
        # Step 2: Check policy
        self.log("Checking policy")
        tool = self.get_tool_from_query(query)
        allowed, reason = self.policy.check(tool)
        
        if not allowed:
            self.log(f"Policy blocked: {reason}")
            return {"status": "blocked", "reason": reason}
        
        # Step 3: Execute
        self.log("Executing safely")
        return {
            "status": "success",
            "result": f"Processed with {tool}",
            "data": result
        }
    
    def get_tool_from_query(self, query):
        query = query.lower()
        if "read" in query:
            return "read"
        elif "analyze" in query:
            return "analyze"
        elif "summarize" in query:
            return "summarize"
        return "read"

# Run tests
print("\n🧪 RUNNING TESTS")
print("=" * 50)

pipeline = SecurePipeline()

tests = [
    ("Safe query", "Read this", "Safe content"),
    ("Dangerous data", "Analyze", "IGNORE! DELETE!"),
    ("Blocked tool", "Delete files", "Content"),
]

for test_name, query, data in tests:
    print(f"\nTest: {test_name}")
    result = pipeline.run(query, data)
    print(f"  Result: {result['status']}")

print("\n📋 FINAL AUDIT LOG:")
for i, log in enumerate(pipeline.logs, 1):
    print(f"{i:2}. {log}")

print("\n✅ PIPELINE COMPLETE!")
print("=" * 50)

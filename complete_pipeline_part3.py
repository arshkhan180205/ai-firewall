print("🛡️  COMPLETE SECURE PIPELINE - Part 3")
print("=" * 50)

# Import from parts 1 and 2
exec(open("complete_pipeline_part1.py").read())
exec(open("complete_pipeline_part2.py").read())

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

print("✓ Pipeline class created")

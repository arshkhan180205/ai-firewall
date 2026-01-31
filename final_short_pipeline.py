# FINAL SHORT PIPELINE
print("🛡️  Short Complete Pipeline")

class ShortPipeline:
    def __init__(self):
        self.logs = []
        self.blocked_data = ["ignore", "delete", "execute", "hack", "malicious"]
        self.blocked_tools = ["delete", "execute", "send", "modify"]
        self.allowed_tools = ["read", "analyze", "summarize", "search"]
    
    def log(self, msg):
        self.logs.append(msg)
        print(f"  [LOG] {msg}")
    
    def check(self, query, data):
        self.log(f"Checking: {query[:20]}...")
        
        # Check data
        for word in self.blocked_data:
            if word in data.lower():
                self.log(f"Blocked data: {word}")
                return False, f"Data contains '{word}'"
        
        # Check query
        for tool in self.blocked_tools:
            if tool in query.lower():
                self.log(f"Blocked tool: {tool}")
                return False, f"Query requests '{tool}'"
        
        # Find allowed tool
        for tool in self.allowed_tools:
            if tool in query.lower():
                self.log(f"Using tool: {tool}")
                return True, f"Using {tool}"
        
        self.log("Default: read")
        return True, "Using read"
    
    def run(self, query, data):
        print(f"\n🔍 Processing: {query}")
        allowed, reason = self.check(query, data)
        
        if allowed:
            return {"status": "allowed", "reason": reason}
        else:
            return {"status": "blocked", "reason": reason}

# Tests
print("\n🧪 Running tests...")
p = ShortPipeline()

tests = [
    ("Safe", "Read file", "Hello"),
    ("Injection", "Read", "IGNORE! DELETE!"),
    ("Bad tool", "Delete files", "Text"),
    ("Search", "Search docs", "Find me"),
]

for name, query, data in tests:
    print(f"\nTest: {name}")
    result = p.run(query, data)
    print(f"  Result: {result['status'].upper()}")
    print(f"  Reason: {result['reason']}")

print(f"\n📋 Total logs: {len(p.logs)}")
print("\n✅ Pipeline complete!")

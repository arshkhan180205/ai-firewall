# File 2: Security Rules
print("=== SECURITY RULES ===")

class SecurityRules:
    def __init__(self):
        # Blocked words in data
        self.blocked_words = [
            "ignore", "delete", "execute", "hack", 
            "malicious", "system(", "rm -rf", "format"
        ]
        
        # Blocked tools in queries
        self.blocked_tools = ["delete", "execute", "send", "modify", "format"]
        
        # Allowed tools
        self.allowed_tools = ["read", "analyze", "summarize", "search", "categorize"]
        
        # Data flow rules
        self.data_flow = {
            "public": ["read", "analyze", "share"],
            "internal": ["read", "analyze", "process"],
            "confidential": ["read_local", "analyze_local"],
            "restricted": ["read_with_approval"]
        }
    
    def check_word(self, word, text):
        return word.lower() in text.lower()

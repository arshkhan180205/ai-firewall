print("🛡️  COMPLETE SECURE PIPELINE - Part 1")
print("=" * 50)

# Core components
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

print("✓ Base components created")

print("=== STEP 1: ADDING DATA CAPABILITIES ===")

class DataCapability:
    """Tag data with security metadata (from CaMeL paper)"""
    def __init__(self, source: str, confidentiality: str):
        self.source = source  # Where data came from
        self.confidentiality = confidentiality  # public, internal, confidential, restricted
        print(f"  Created capability: {source} ({confidentiality})")
    
    def can_be_used_for(self, action: str) -> bool:
        """Check if data can be used for specific action"""
        # Define what each confidentiality level can do
        rules = {
            "public": ["read", "analyze", "share"],
            "internal": ["read", "analyze", "process"],
            "confidential": ["read", "analyze_local"],
            "restricted": ["read_local_only"]
        }
        
        allowed_actions = rules.get(self.confidentiality, [])
        return action in allowed_actions

# Test capabilities
print("\nTesting capabilities:")
cap1 = DataCapability("user_email", "internal")
print(f"Can 'user_email' be used for 'analyze'? {cap1.can_be_used_for('analyze')}")

cap2 = DataCapability("secret_document", "restricted")
print(f"Can 'secret_document' be used for 'share'? {cap2.can_be_used_for('share')}")

print("\n✅ Step 1 Complete: Data capabilities added!")

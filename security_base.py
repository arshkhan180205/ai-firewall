# File 1: Basic Security Base Class
print("=== SECURITY BASE CLASS ===")

class SecurityBase:
    def __init__(self):
        print("Security system initialized")
        self.audit_log = []
    
    def log(self, action, decision, reason):
        entry = f"{action} -> {decision}: {reason}"
        self.audit_log.append(entry)
        print(f"  [LOG] {entry}")
    
    def show_logs(self):
        print("\n📋 AUDIT LOG:")
        for i, entry in enumerate(self.audit_log, 1):
            print(f"{i:2}. {entry}")

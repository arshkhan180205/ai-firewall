print("✅ Data Flow Policies: Simple version")

class DataFlowController:
    def __init__(self):
        print("Data flow controller created")
    
    def check_flow(self, source, target):
        allowed = [
            ("internal", "analyze"),
            ("web", "read"),
            ("email", "read")
        ]
        
        if (source, target) in allowed:
            return True
        else:
            return False

# Test
if __name__ == "__main__":
    controller = DataFlowController()
    print("Check (internal, analyze):", controller.check_flow("internal", "analyze"))
    print("Check (internal, delete):", controller.check_flow("internal", "delete"))

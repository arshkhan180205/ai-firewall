print("✅ Logger module loaded")

class AuditLogger:
    def __init__(self):
        self.logs = []
        print("AuditLogger created")
    
    def log(self, message):
        self.logs.append(message)
        print(f"📝 Logged: {message}")
    
    def show_logs(self):
        print(f"\nTotal logs: {len(self.logs)}")
        for log in self.logs:
            print(f"  - {log}")

# Test code when run directly
if __name__ == "__main__":
    logger = AuditLogger()
    logger.log("Test message 1")
    logger.log("Test message 2")
    logger.show_logs()

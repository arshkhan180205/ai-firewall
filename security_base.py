print("=== SECURITY BASE CLASS ===")

class SecurityBase:
    def __init__(self):
        self.audit_log = []  # <-- add this line

    def log(self, stage, status, message):
        entry = f"[{stage}] {status}: {message}"
        self.audit_log.append(entry)  # <-- add this line
        print(entry)

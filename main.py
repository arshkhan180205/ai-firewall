print("✅ Main Application: Simple version")
print("🛡️  Agentic Firewall MVP")

from src.planner import create_plan
from src.secure_interpreter import SecureInterpreter
from src.logger import AuditLogger

def main():
    print("\n1. Creating plan...")
    plan = create_plan("Find and summarize documents")
    
    print("\n2. Initializing interpreter...")
    interpreter = SecureInterpreter()
    
    print("\n3. Initializing logger...")
    logger = AuditLogger()
    logger.log("Pipeline started")
    
    print("\n4. Executing plan...")
    result = interpreter.execute(plan)
    
    print("\n5. Logging results...")
    logger.log(f"Execution result: {result}")
    logger.show_logs()
    
    print("\n🎉 Pipeline completed successfully!")

if __name__ == "__main__":
    main()

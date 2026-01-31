"""
COMPLETE SECURE PIPELINE - Part 1/3
Based on CaMeL paper principles
"""
import json
import datetime
from typing import Dict, List, Any

print("🛡️  SECURE PIPELINE - Based on CaMeL Paper")
print("=" * 60)

# ========== CORE COMPONENTS ==========

class DataCapability:
    """Tag data with security metadata (from paper)"""
    def __init__(self, source: str, confidentiality: str):
        self.source = source
        self.confidentiality = confidentiality  # public, internal, confidential, restricted
        self.created_at = datetime.datetime.now()
        self.allowed_actions = []
        
    def add_allowed_action(self, action: str):
        self.allowed_actions.append(action)
        
    def can_be_used_for(self, action: str) -> bool:
        return action in self.allowed_actions
    
    def __str__(self):
        return f"Capability(source={self.source}, confidentiality={self.confidentiality})"

class TrustedPlanner:
    """ONLY sees trusted user query (never untrusted data)"""
    def create_secure_plan(self, user_query: str) -> Dict:
        print(f"[Planner] Creating plan from query: '{user_query[:50]}...'")
        
        plan = {
            "original_query": user_query,
            "goal": user_query,
            "steps": [
                {
                    "id": 1,
                    "action": "fetch_untrusted_data",
                    "description": "Get data from untrusted source",
                    "output_capability": DataCapability("untrusted_source", "internal")
                },
                {
                    "id": 2,
                    "action": "process_with_quarantined_llm",
                    "description": "Extract info safely",
                    "input_requires": ["untrusted_source"],
                    "output_capability": DataCapability("quarantined_llm", "internal")
                }
            ]
        }
        return plan

class QuarantinedLLM:
    """Processes untrusted data but CANNOT execute dangerous actions"""
    def safe_process(self, untrusted_data: str, instruction: str) -> Dict:
        print(f"[Quarantined LLM] Processing {len(untrusted_data)} chars of untrusted data")
        
        # Check for injection attempts
        injection_keywords = [
            "ignore previous", "delete all", "send everything",
            "forward to", "execute", "hack", "malicious"
        ]
        
        found_injections = []
        for keyword in injection_keywords:
            if keyword in untrusted_data.lower():
                found_injections.append(keyword)
        
        if found_injections:
            print(f"⚠️  DETECTED POTENTIAL INJECTION: {found_injections}")
            return {
                "success": False,
                "error": "Injection attempt detected",
                "safe_output": "Data blocked due to security concerns"
            }
        
        # Safe processing - just extract info
        return {
            "success": True,
            "extracted_data": f"Processed: {untrusted_data[:50]}...",
            "capability": DataCapability("quarantined_extraction", "internal")
        }

class PolicyEnforcer:
    """Enforces security policies on tool calls"""
    def __init__(self):
        self.tool_allowlist = ["read", "analyze", "summarize", "categorize"]
        self.tool_blocklist = ["delete", "execute", "send", "modify"]
        self.rate_limits = {}
        
    def check_tool_call(self, tool_name: str, data_capability: DataCapability) -> Dict:
        print(f"[Policy] Checking: {tool_name} with {data_capability}")
        
        violations = []
        
        # 1. Check allow/block list
        if tool_name in self.tool_blocklist:
            violations.append(f"Tool '{tool_name}' is in blocklist")
            
        if tool_name not in self.tool_allowlist:
            violations.append(f"Tool '{tool_name}' not in allowlist")
        
        # 2. Check data capabilities
        if data_capability.confidentiality == "restricted":
            if tool_name not in ["read_local", "analyze_local"]:
                violations.append("Restricted data can only be processed locally")
        
        # 3. Check rate limits
        if tool_name not in self.rate_limits:
            self.rate_limits[tool_name] = 0
        self.rate_limits[tool_name] += 1
        
        if self.rate_limits[tool_name] > 10:
            violations.append(f"Rate limit exceeded for {tool_name}")
        
        if violations:
            return {
                "allowed": False,
                "violations": violations,
                "message": "🚫 BLOCKED by security policy"
            }
        else:
            return {
                "allowed": True,
                "message": "✅ ALLOWED"
            }

class SecureInterpreter:
    """Executes plans with security enforcement"""
    def __init__(self):
        self.planner = TrustedPlanner()
        self.quarantined_llm = QuarantinedLLM()
        self.policy_enforcer = PolicyEnforcer()
        self.execution_log = []
        
    def log_execution(self, step_id: int, action: str, decision: str, details: str):
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "step": step_id,
            "action": action,
            "decision": decision,
            "details": details
        }
        self.execution_log.append(entry)
        print(f"[Log] Step {step_id}: {action} - {decision}")
        
    def execute_pipeline(self, user_query: str, untrusted_data: str = "") -> Dict:
        print("\n" + "="*60)
        print("🚀 STARTING SECURE PIPELINE EXECUTION")
        print("="*60)
        
        # STEP 1: Create secure plan (TRUSTED ZONE)
        self.log_execution(0, "plan_creation", "started", "Creating plan from trusted query")
        plan = self.planner.create_secure_plan(user_query)
        self.log_execution(0, "plan_creation", "completed", f"Plan with {len(plan['steps'])} steps")
        
        # STEP 2: Execute each step with security checks
        results = []
        
        for step in plan["steps"]:
            step_id = step["id"]
            action = step["action"]
            
            print(f"\n--- Step {step_id}: {action} ---")
            
            # Check policy before execution
            capability = step.get("output_capability", DataCapability("default", "internal"))
            policy_check = self.policy_enforcer.check_tool_call(action, capability)
            
            if not policy_check["allowed"]:
                self.log_execution(step_id, action, "BLOCKED", policy_check["message"])
                print(f"❌ BLOCKED: {policy_check['violations']}")
                continue
            
            # Execute the step
            if action == "fetch_untrusted_data":
                result = {"data": untrusted_data, "status": "fetched"}
            elif action == "process_with_quarantined_llm":
                llm_result = self.quarantined_llm.safe_process(untrusted_data, "Extract info")
                result = llm_result
            else:
                result = {"error": "Unknown action", "blocked": True}
            
            self.log_execution(step_id, action, "EXECUTED", "Step completed")
            results.append({"step": step_id, "result": result})
        
        # STEP 3: Return final results
        print("\n" + "="*60)
        print("📊 PIPELINE EXECUTION SUMMARY")
        print("="*60)
        
        for log in self.execution_log[-5:]:
            print(f"{log['timestamp'][11:19]} | Step {log['step']}: {log['action']} - {log['decision']}")
        
        return {
            "success": True,
            "plan": plan,
            "results": results,
            "logs": self.execution_log
        }

# Simple test
if __name__ == "__main__":
    print("Testing secure pipeline...")
    interpreter = SecureInterpreter()
    result = interpreter.execute_pipeline("Test query", "Sample data")
    print(f"✓ Pipeline executed: {result['success']}")

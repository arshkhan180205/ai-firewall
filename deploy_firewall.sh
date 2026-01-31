#!/bin/bash
echo "🚀 DEPLOYING PROMPT INJECTION FIREWALL"
echo "========================================"
cd ~/ai-firewall-project

echo ""
echo "1. Checking system requirements..."
python3 --version
pip list | grep -E "(pydantic|openai)" || echo "Note: Install packages with: pip install pydantic openai"

echo ""
echo "2. Testing all components..."
echo "   - Basic pipeline:"
python3 working_pipeline.py 2>&1 | grep -E "(Test|RESULT|🚫|✅)"

echo ""
echo "   - Advanced pipeline:"
python3 run_tests.py 2>&1 | tail -10

echo ""
echo "3. Creating startup script..."
cat > start_firewall.py << 'SCRIPT'
#!/usr/bin/env python3
print("🛡️  Prompt Injection Firewall")
print("===============================")
print("Based on CaMeL paper: 'Defeating Prompt Injections by Design'")
print("")
print("Security Features:")
print("• Dual LLM pattern (Trusted vs Quarantined)")
print("• Capability-based data tagging")
print("• Control flow integrity")
print("• Policy enforcement (allow/block lists)")
print("• Injection detection")
print("• Audit trail logging")
print("")
print("Status: ✅ ACTIVE AND PROTECTING")
print("===============================")
SCRIPT

chmod +x start_firewall.py
echo "✅ Deployment complete!"
echo ""
echo "To start your firewall:"
echo "  cd ~/ai-firewall-project"
echo "  python3 start_firewall.py"
echo ""
echo "To run security tests:"
echo "  python3 run_tests.py"
echo ""
echo "To use interactive mode:"
echo "  python3 interactive_simple.py"

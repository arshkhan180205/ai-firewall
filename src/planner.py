# SIMPLE PLANNER - NO OPENAI

print("✅ Planner: Working without OpenAI")

def create_plan(query):
    """Create a simple mock plan"""
    return {
        "query": query,
        "steps": [
            {"id": 1, "action": "search", "params": {"q": query}},
            {"id": 2, "action": "extract", "params": {"text": "sample"}}
        ]
    }

# Test
if __name__ == "__main__":
    plan = create_plan("test query")
    print(f"Created plan with {len(plan['steps'])} steps")

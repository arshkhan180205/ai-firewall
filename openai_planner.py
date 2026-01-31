import openai
import os
from dotenv import load_dotenv

load_dotenv()

class OpenAIPlanner:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        openai.api_key = self.api_key
    
    def create_secure_plan(self, query):
        """Use OpenAI to create a secure plan"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a security planner. Create a safe execution plan."},
                    {"role": "user", "content": f"Plan steps for: {query}"}
                ],
                max_tokens=200
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {e}"

# Test (requires API key)
# planner = OpenAIPlanner()
# print(planner.create_secure_plan("Analyze document"))

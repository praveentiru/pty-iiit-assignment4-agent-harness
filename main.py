import sys
import os
import tools
import agent
from google import genai


tools.init()

# Part 3: Tool calling cycle with a single loop
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
agent.init(session_client=client)
user_query = sys.stdin.readline().strip()
response = agent.call_agent(user_query=user_query)
print(response)


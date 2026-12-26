import sys
import os
import tools
import agent
import planner
from google import genai


tools.init()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Query from command line
user_query = sys.stdin.readline().strip()

# Part 5: Build a plan using model
planner.init(session_client=client)
response = planner.build_plan(user_query=user_query)
print(f'Agent plan:')
print(response)

# Part 3 and 4: Tool calling cycle in a loop
agent.init(session_client=client)
response = agent.call_agent(user_query=user_query)
print(response)


import sys
import os
import tools
import agent
import planner
import config
import schemas
import reflector
from google import genai


# Initialize environment
config.init()

# Initialize database
tools.init()

# Initialize AI client
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
separtor = "".join(["-" for i in range(50)])

# Get user query from command line
print("Enter user prompt here:")
user_query = sys.stdin.readline().strip()

# Part 5: Build a plan using model
planner.init(session_client=client)
response = planner.build_plan(user_query=user_query)
print(f'Agent plan:')
print(response)
print(separtor)

# Part 3 and 4: Tool calling cycle in a loop
agent.init(session_client=client)
response = agent.call_agent(user_query=user_query)
print("Agent response:")
print(response["final_response"])
print(separtor)
print("Agent traces")
print(response["traces"])
print(separtor)

# Part 6: Perform reflection
tool_list = schemas.get_tool_list()
reflection_result = reflector.reflect_agent_execution(
    client=client,
    user_query=user_query,
    available_tools=tool_list,
    traces=response["traces"]
)
print(reflection_result)

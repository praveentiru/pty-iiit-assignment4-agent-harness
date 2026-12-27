# Planner which plans agent actions

from google import genai
from google.genai import types
from schemas import function_registry, flightops_tool
import os

client = None
system_prompt = """You are a flight ops engineer. 
Identify the goal of the user query and build a plan.
Do not trigger any tool calls.
Output the response in following format:
Goal:
{Use goal}

Plan:
{Numbered steps of the plan}"""
config = types.GenerateContentConfig(
    tools=[flightops_tool]
)
MAX_STEPS = 10

def init(session_client:genai.Client):
    global client 
    client = session_client

def build_plan(user_query:str):
    contents: list[types.Content | str] = [system_prompt + user_query]
    model = os.getenv("MODEL")
    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=config
    )

    return response.text

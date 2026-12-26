# Tool calling agent loop

from google import genai
from google.genai import types
import os
import time
from schemas import function_registry, flightops_tool

client = None
model = "gemini-3.1-flash-lite"
system_prompt = """You are a flight ops engineer. 
Use the tools provided to you to respond to user queries. 
If appropriate tool is not available, then say so. 
Use only data provided by tools and nothing else."""
config = types.GenerateContentConfig(
    tools=[flightops_tool]
)
MAX_STEPS = 10

def init(session_client:genai.Client):
    global client 
    client = session_client

def call_agent(user_query:str):
    contents: list[types.Content | str] = [system_prompt + user_query]
    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=config
    )

    for i in range(1, MAX_STEPS):
        if response.function_calls:
            print(f'Number of function calls requested: {len(response.function_calls)}')
            print('Function calls requested:')
            call = response.function_calls[0]
            print(f'\tFunction call requested: {call.name}')
            print(f'\t\tFunction call parameter: {call.args}')
            fn = function_registry[call.name]
            result = fn(**call.args)
            print(f'Function response: {result}')

            contents.append(response.candidates[0].content)
            contents.append(
                types.Content(
                    role="tool",
                    parts=[
                        types.Part.from_function_response(
                            name=call.name,
                            response={"result": result}
                        )
                    ]
                )
            )

            response = client.models.generate_content(
                model=model,
                contents=contents,
                config=config
            )
        else:
            return response.text
        time.sleep(10)        

    return f'Agent failed after {MAX_STEPS} tool calls'

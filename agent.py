# Tool calling agent loop

from google import genai
from google.genai import types
import os
import time
from schemas import function_registry, flightops_tool
import toon_format

client = None
system_prompt = """You are a flight ops engineer. 
Use the tools provided to you to respond to user queries. 
If appropriate tool is not available, then say so. 
Use only data provided by tools and nothing else."""
config = types.GenerateContentConfig(
    tools=[flightops_tool]
)

def init(session_client:genai.Client):
    global client 
    client = session_client

def call_agent(user_query:str):
    model = os.getenv("MODEL")
    MAX_STEPS = int(os.getenv("MAX_STEPS"))
    token_count:int = 0
    contents: list[types.Content | str] = [system_prompt + user_query]
    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=config
    )
    function_traces = []

    for i in range(1, MAX_STEPS):
        if response.function_calls:
            # print(f'Number of function calls requested: {len(response.function_calls)}')
            # print('Function calls requested:')
            call = response.function_calls[0]
            # print(f'\tFunction call requested: {call.name}')
            # print(f'\t\tFunction call parameter: {call.args}')
            token_count += response.usage_metadata.total_token_count
            fn = function_registry[call.name]
            result = fn(**call.args)
            # print(f'Function response: {result}')
            # Translate to toon
            toon_result = toon_format.dumps(result)

            trace = {
                "type": "tool_call",
                "step": i,
                "name": call.name,
                "arguments": call.args,
                "response": result
            }
            function_traces.append(trace)
            contents.append(response.candidates[0].content)
            contents.append(
                types.Content(
                    role="tool",
                    parts=[
                        types.Part.from_function_response(
                            name=call.name,
                            response={"result": toon_result}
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
            function_traces.append({
                "type": "final_response",
                "step": i,
                "text": response.text,
                "finish_reason": str(response.candidates[0].finish_reason)
            })
            print(f'Total token usage: {token_count + response.usage_metadata.total_token_count}')
            return {
                "final_response": response.text,
                "traces": function_traces
            }
        time.sleep(10)        

    function_traces.append({
        "type": "final_response",
        "step": MAX_STEPS,
        "text": "",
        "finish_reason": "MAX_STEPS exceeded"
    })
    print(f'Total token usage: {token_count + response.usage_metadata.total_token_count}')
    return {
        "final_response": f'Agent failed after {MAX_STEPS} tool calls',
        "traces": function_traces
    }

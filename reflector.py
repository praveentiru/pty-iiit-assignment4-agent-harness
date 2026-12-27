# Perform reflection on agent execution

from google import genai
from google.genai import types
from pydantic import BaseModel, Field
import os

class ToolCallIssue(BaseModel):
    tool_name: str = Field(description="Name of the tool that was called or should have been called.")
    issue_type: str = Field(description="One of: wrong_tool, bad_arguments, redundant_call, missed_tool, error_ignored.")
    explanation: str = Field(description="Why this call was suboptimal or incorrect.")
    suggested_fix: str = Field(description="How the tool should be called instead.")

class ReflectionResult(BaseModel):
    passed: bool = Field(description="True if tool usage was appropriate and complete.")
    score: int = Field(description="Quality score from 1 (poor) to 5 (optimal).")
    issues: list[ToolCallIssue] = Field(description="Specific tool-calling issues found.")
    retry_guidance: str = Field(description="Concise instruction to inject back into the agent if retrying.")


def reflect_agent_execution(client:genai.Client, 
                            user_query:str, 
                            available_tools:list[types.FunctionDeclaration], 
                            traces:list[dict]) -> ReflectionResult:
    tools_summary = [
        {"name": t.name, "description": t.description} 
        for t in available_tools
    ]

    critic_prompt = """
Evaluate how the agent called tools to satisfy the user's request.

User Request:
{user_query}

Available Tools:
{json.dumps(tools_summary, indent=2)}

Actual Tool Call Trace:
{json.dumps(traces, indent=2)}

Check for:
- Wrong tool chosen or unnecessary/redundant calls
- Missing, malformed, or wrong-typed arguments
- Ignoring errors returned by a previous tool call
- Missing a required tool call
"""
    model = os.getenv("MODEL")
    response = client.models.generate_content(
        model=model,
        contents=critic_prompt,
        config=types.GenerateContentConfig(
            system_instruction="You are a strict tool-use evaluator. Be concrete and concise.",
            response_mime_type="application/json",
            response_schema=ReflectionResult,
            temperature=0
        )
    )
    return response.parsed

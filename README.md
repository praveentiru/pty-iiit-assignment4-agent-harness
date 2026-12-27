# FlightOps - Agent for all flight operations of AeroWing

This is an agent that acts as senior FlightOps manager who is capable answering all questions

## Usage notes

- Example queries:
    - Is SB145 likely to depart on time?
    - Will AI2889 reach destination on time?
    - Is Priya Kulkarni likely to reach destination on time?
    - List available gates at HYD
    - List available gates at Hyderabad

- Check the files in data folder to build appropriate queries

## Response to questions

- In Assignment 03, grounding meant retrieving the right passage. Here, it means calling the right tool. How do the risks of the second kind differ from those of the first?
    - In Assignment 03, the risk was retrival of text purely based on vector distance which might not be intended response or, in certain cases where appropriate information was not available it mean hallucination. Here when calling tool we are exposed to new set of risks. 
    One, Identifying appropriate tool based on description. Bad description can result in call to inappropriate tool. 
    Two, LLM calling the tool with proper function parameter. In the current tooling, LLM calls get_flight_status with flight_id sometimes and flight_number sometimes. This creates risk of failure. 
    Three, accurately interpreting return result of tool. Return result is a json whose schema is not documented in tool schema which means LLM has to interpret the result each time. Incorrect interpretation will result in errors

- Suppose you rename a parameter in tools.py but forget to update schemas.py. What happens when the model calls that tool, and how could you detect the mismatch before a user does?
    - We need to build agent evaluation tests to catch these errors. Current project only tests whether tools work as expected by calling on the function. We need to build a test cases that evaluate agent's tool calls, results to test whether they are aligned with what is expected of them. This type of test suites allow Agentic applications to be tested as they evolve over time. Certain changes that test suites should validate are change in model, change in tool definition, tuning of system prompts

- AeroWing later wants FlightOps to cancel bookings or reassign gates, not just look things up. How does that change the risk of letting the agent call tools on its own, and what safeguard would you add?
    - Once we move from read-only actions to changes that affect operations, safeguards need to be tighter. These kind of changes should come with operational and policy guardrails that agents might not be fully aware. [Air Canada lawsuit](https://www.bbc.com/travel/article/20240222-air-canada-chatbot-misinformation-what-travellers-should-know) showed that organizations will be held liable for actions of AI bots. Airline will be liable for unintended cancellations or, physical disruption due to improper gate planning. There are two ways that I think of how this can be addressed:
        1. Document operational boundaries in prompt clearly to provide LLM appropriate context
        2. Build a deterministic rule engine which can be used by LLM to validate it's planned actions
    Option 2 where possible is preferable as it provides LLM with a deterministic response of whether a particular action is allowed or, not. But, this option might not be able to respond to entire solution space that LLM might be exploring. In the end, it will be a trade-off based on criticality and cost of failure of process. In such cases, one would have to device a confidence scoring method where increased uncertainity should direct agent to seek human decision.

- In your experiments, which mattered more for choosing the right tool at the right time: the tool descriptions or the system prompt? Support your answer with an observation from Part 2 or Part 4.
    - System prompt used by me very simple. Model has been able to build proper plans with this prompt. Description of the tool had much higher impact on selection of tool. When I created description for tools which creates a overlap, there were instances where model called incorrect tools. System prompt seems to build a execution plan which is converted to tool calls. This conversion is where description plays critical role.


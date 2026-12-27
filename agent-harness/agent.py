import json
from tools import TOOL_SCHEMAS, execute_tool

INSTRUCTIONS = """
You are a mathematical agent.

Use the available tools for arithmetic calculations.
Do not invent tool results.

If a tool fails, inspect the error and correct
your request when possible.

Return a clear final answer when the task is complete.
"""

class Agent:
    def __init__(self, model, max_steps=10):
        self.model=model
        self.max_steps=max_steps

    def run(self, goal):
        history = [
            {"role": "user", "content": goal}
        ]

        for step in range(self.max_steps):
            print(f"\n--- Step {step + 1} ---")

            response = self.model.generate(
                history=history,
                tools=TOOL_SCHEMAS,
                instructions=INSTRUCTIONS
            )

            if response.status != "completed":
                raise RuntimeError(f"Model response: {response.status}")
            
            history.extend(response.output)

            tool_calls = [item for item in response.output if item.type == "function_call"]
            
            if not tool_calls:
                if not response.output_text:
                    raise RuntimeError("Empty final response")
                return response.output_text
            
            for call in tool_calls:
                print("Tool:", call.name, "with arguments", call.arguments)
                result = execute_tool(call.name, call.arguments)
                print("Result", result)
                history.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps(result)
                })
        raise RuntimeError("Maximum steps exceeded")
                
            

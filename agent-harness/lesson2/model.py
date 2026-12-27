import os
from openai import OpenAI

class OpenAIModel:
    def __init__(self, model=None):
        self.client = OpenAI(timeout=30.0, max_retries=0)
        self.model = model or os.environ["OPENAI_MODEL"]
    
    def generate(self, history, tools, instructions):
        return self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=history,
            tools=tools,
            parallel_tool_calls=False,
            max_output_tokens=2048
        )

class MockModel:
    def __init__(self):
        self.step = 0

    def generate(self, messages):
        self.step += 1
        
        if self.step == 1:
            return {
                "type": "tool_call",
                "tool": "add",
                "arguments": {
                    "a": 5,
                    "b": 3
                }
            }
        
        if self.step == 2:
            previous_message = messages[-1]["content"]
    
            return {
                "type": "tool_call",
                "tool": "multiply",
                "arguments": {
                    "a": previous_message,
                    "b": 2
                }
            } 
        if self.step == 3:
            previous_message = messages[-1]["content"]
            return {
                "type": "tool_call",
                "tool": "subtract",
                "arguments": {
                    "a": previous_message,
                    "b": 3
                }
            }
        return {
            "type": "final",
            "content": messages[-1]["content"]
        }

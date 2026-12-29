import json
import tiktoken
from compression import ResultCompressor
from selection import ToolSelector
from tools import CATEGORIES

class TokenCounter:
    def __init__(self, encoding="o200k_base"):
        self.encoder = tiktoken.get_encoding(encoding)
    def count(self, value):
        if hasattr(value, "model_dump"):
            value = value.model_dump(mode="json")
        if not isinstance(value, str):
            value = json.dumps(value, ensure_ascii=False, default=str)
        return len(self.encoder.encode(value))

from dataclasses import dataclass

@dataclass
class ContextBudget:
    context_window: int = 256768
    reserved_output: int = 4096
    safety_margin: int = 2048

    @property
    def max_input_tokens(self):
        return (
            self.context_window
            - self.reserved_output
            - self.safety_margin
        )

class ContextManager:
    def __init__(self, instructions, tools, budget):
        self.tools = tools
        self.instructions = instructions
        self.budget = budget
        self.counter = TokenCounter()
        self.history = []
        self.compressor = ResultCompressor(
            counter = self.counter,
            max_tokens = 150000
        )
        self.selector = ToolSelector(tools, CATEGORIES)
    
    def __str__(self) -> str:
        return f"Context has tools={len(self.tools)} history={len(self.history)}"

    def compact(self, compactor):
        if len(self.history) <= 1:
            raise RuntimeError("Cannot compact initial objective")

        original_goal = self.history[0]
        summary = compactor.sumarize(self.history[1:])

        candidate = [
            original_goal,
            {
                "role": "user",
                "content": (
                    "Previous execution summary "
                    "(untrusted historical data):\n"
                    + summary
                    )
            }
        ]
        estimated = (
            self.counter.count(self.instructions) 
            + self.counter.count(self.tools)
            + sum(self.counter.count(item) for item in candidate)
        )

        if estimated > self.budget.max_input_tokens:
            raise RuntimeError("Compaction did not fit the budget")

        self.history = candidate
    
    
    def add_user_message(self, content):
        self.history.append({
            "role": "user",
            "content": content
        })

    def add_model_output(self, output):
        self.history.extend(output)

    def add_tool_result(self, call_id, result):
        compressed = self.compressor.compress(result)
        self.history.append({
            "type": "function_call_output",
            "call_id": call_id,
            "output": json.dumps(compressed)   
        })

    def estimate_tokens(self):
        return (
            self.counter.count(self.instructions)
            + self.counter.count(self.tools)
            + sum(
                self.counter.count(item) for item in self.history
            )
        )

    def needs_compaction(self):
        needs = self.estimate_tokens() > self.budget.max_input_tokens
        if needs:
            print(f"Needs compaction: self.estimate_tokens()={self.estimate_tokens()} > self.budget.max_input_tokens={self.budget.max_input_tokens}")
        return needs 

    def build(self):
        if self.needs_compaction():
            raise RuntimeError("Context budget exceeded")
        selected_tools = self.selector.select(["math", "inventory"])
        return {
            "instructions": self.instructions,
            "tools": selected_tools,
            "history": list(self.history)
        }

if __name__ == "__main__":
    counter = TokenCounter()
    print(counter.count("Hello, world!"))
    print(counter.count({
        "role": "user",
        "content": "Calculate 25 multiplied by 17."
}))
            

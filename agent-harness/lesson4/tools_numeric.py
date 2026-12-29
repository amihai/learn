from typing import override
from tools_base import BaseToolSet
import json
import math


def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float: 
    return a * b

def divide(a: float, b:float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

TOOLS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}

def make_schema(name, description):
    return {
        "type": "function",
        "name": name,
        "description": description,
        "stric": True,
        "parameters": {
            "type": "object",
            "properties":{
                "a": {
                    "type": "number",
                    "description": "First operand"
                },
                "b": {
                    "type": "number",
                    "description": "Second operand"
                }
            },
            "required": ["a", "b"],
            "additionalProperties": False
        }  
    }


TOOL_SCHEMAS = [
    make_schema("add", "Add two numbers"),
    make_schema("subtract", "Subtract b from a"),
    make_schema("multiply", "Multiply two numbers"),
    make_schema("divide", "Divide a by b")
]

class NumericTools(BaseToolSet):
    @override
    def get_tools(self) -> dict:
        return TOOLS
    @override
    def get_tool_schemas(self) -> list:
        return TOOL_SCHEMAS
    @override
    def validate_aerguments(self, args):
        if set(args) != {"a", "b"}:
            raise ValueError("Expected arguments a and b")
  
        for value in args.values():
            if type(value) not in (int, float):
                raise ValueError("Expected numeric arguments")
            if type(value) is float and not math.isfinite(value):
                raise ValueError("Expected finite numbers")
    @override
    def validate_result(self, result):
        if not math.isfinite(result):
            raise ValueError("Non-finite result")
        

    

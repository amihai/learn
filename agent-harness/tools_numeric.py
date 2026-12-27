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


def execute_tool(name, arguments):
    if name not in TOOLS:
        return {
            "ok": False,
            "error": f"Unknown tool: {name}"
        }
    try:
        args = json.loads(arguments)
        if not isinstance(args, dict):
            raise ValueError("Expected an Object")
        
        if set(args) != {"a", "b"}:
            raise ValueError("Expected arguments a and b")
        
        for value in args.values():
            if type(value) not in (int, float):
                raise ValueError("Expected numeric arguments") 
            if type(value) is float and not math.isfinite(value):
                raise ValueError("Expected finite numbers")

        result = TOOLS[name](**args)

        if not math.isfinite(result):
            raise ValueError("Non-finite result")

        return {
            "ok": True,
            "result": result
        }
    except (ValueError, TypeError, ArithmeticError) as e:
        return {
            "ok": False,
            "error": str(e)
        }

    
if __name__ == "__main__":
    print(execute_tool(
        "multiply",
        '{"a": 5, "b": 3}'
    ))
    print(execute_tool(
        "divide",
        '{"a": 5, "b": 0}'
    ))

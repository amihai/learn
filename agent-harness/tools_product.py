import json
import math

PRODUCTS = {
    "laptop": {
        "price": 1200,
        "stock": 15
    },
    "monitor": {
        "price": 350,
        "stock": 8
    },
    "keyboard": {
        "price": 80,
        "stock": 30
    }
}

def get_product_price(product: str):
    return PRODUCTS[product]["price"]

def get_product_stock(product: str):
    return PRODUCTS[product]["stock"]

TOOLS = {
    "get_product_stock": get_product_stock,
    "get_product_price": get_product_price
}

def make_product_schema(name, description):
    return {
        "type": "function",
        "name": name,
        "description": description,
        "stric": True,
        "parameters": {
            "type": "object",
            "properties": {
                "product": {
                    "type": "string",
                    "description": "The product that we want to interogate"
                }
            }
        }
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
    make_product_schema("get_product_stock", "Get the stock of the product"),
    make_product_schema("get_product_price", "Get the price of the product")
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
        
        if "get_product" in name:
            if set(args) != {"product"}:
                raise ValueError("Expected arguments a and b")
            if type(args["product"]) != str:
                raise ValueError(f"Expected argument to be a string instead got {type(args["product"])}")
        else:
            if set(args) != {"a", "b"}:
                raise ValueError("Expected arguments a and b")
        
            for value in args.values():
                if type(value) not in (int, float):
                    raise ValueError("Expected numeric arguments") 
                if type(value) is float and not math.isfinite(value):
                    raise ValueError("Expected finite numbers")

        result = TOOLS[name](**args)

        if "get_product" not in name and  not math.isfinite(result):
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

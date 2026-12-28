
from tools_product import ProductTools
from tools_numeric import NumericTools


tools = []
tools.append(ProductTools())
tools.append(NumericTools())

CATEGORIES = {
    "math": [
        "add",
        "subtract",
        "multiply",
        "divide"
    ],
    "inventory": [
        "get_product_price",
        "get_product_stock"
    ]
}


TOOL_SCHEMAS = []

for tool in tools:
    TOOL_SCHEMAS.extend(tool.get_tool_schemas())


def execute_tool(name, arguments):
    for tool in tools:
        if name in tool.get_tools():
            return tool.execute_tool(name, arguments)
    raise RuntimeError(f"Tool not found {name}")
       


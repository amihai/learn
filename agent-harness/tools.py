import json
import math

import tools_product
import tools_numeric
from tools_product import TOOLS as PRODUCT_TOOLS
from tools_numeric import TOOLS as NUMERIC_TOOLS

from tools_product import TOOL_SCHEMAS as PRODUCT_TOOL_SCHEMAS
from tools_numeric import TOOL_SCHEMAS as NUMERIC_TOOL_SCHEMAS


TOOLS = {
}
TOOLS.update(PRODUCT_TOOLS)
TOOLS.update(NUMERIC_TOOLS)

TOOL_SCHEMAS = []
TOOL_SCHEMAS.extend(PRODUCT_TOOL_SCHEMAS)
TOOL_SCHEMAS.extend(NUMERIC_TOOL_SCHEMAS)


def execute_tool(name, arguments):
    if name in PRODUCT_TOOLS:
        return tools_product.execute_tool(name, arguments)
    if name in NUMERIC_TOOLS:
        return tools_numeric.execute_tool(name, arguments)
    raise RuntimeError(f"Tool not found {name}")
       

    
if __name__ == "__main__":
    print(execute_tool(
        "multiply",
        '{"a": 5, "b": 3}'
    ))
    print(execute_tool(
        "divide",
        '{"a": 5, "b": 0}'
    ))

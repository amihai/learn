
from tools_product import ProductTools
from tools_numeric import NumericTools
from tools_report import ReportTools

tools = []
tools.append(ProductTools())
tools.append(NumericTools())
tools.append(ReportTools())

math_category = [tool for tool in NumericTools().get_tools()]
inventory_category = [tool for tool in ProductTools().get_tools()]
inventory_category.extend([tool for tool in ReportTools().get_tools()])

CATEGORIES = {
    "math": math_category,
    "inventory": inventory_category
}

print(f"CATEGORIES={CATEGORIES}")


TOOL_SCHEMAS = []

for tool in tools:
    TOOL_SCHEMAS.extend(tool.get_tool_schemas())


def execute_tool(name, arguments):
    for tool in tools:
        if name in tool.get_tools():
            return tool.execute_tool(name, arguments)
    raise RuntimeError(f"Tool not found {name}")
       


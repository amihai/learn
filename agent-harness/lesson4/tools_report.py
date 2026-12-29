from typing import override
from tools_base import BaseToolSet

def calculate_inventory_value(result = None, report = None):
    products = result if result else report
    products = products.get("report", products)
    products = products.get("result", products)
    return {
        "products": len(products),
        "total_inventory_value": sum(
            item["price"] * item["stock"] for item in products
        )
    }
def generate_report(rows: int):
    if type(rows) is not int:
        raise ValueError("Expected integer")
    if not 1 <= rows <= 5000:
        raise ValueError("Rows must be in 1-5000")
    
    return [
        {
            "id": i,
            "product": f"product_{i}",
            "price": i * 10,
            "stock": i % 20
        } for i in range(1, rows + 1)
    ]

TOOLS = {
    "generate_report": generate_report,
    "calculate_inventory_value": calculate_inventory_value
}

def make_calculate_inventory_schema(name, description):
      return {
          "type": "function",
          "name": name,
          "description": description,
          "stric": False,
          "parameters": {
              "type": "object",
              "properties":{
                  "report": {
                     "type": "object",
                      "description": "The report result with products price and stock",
                      "additionalProperties": True
                  },
               },
               "required": ["report"],
               "additionalProperties": False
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
                  "rows": {
                     "type": "number",
                      "description": "Numbers of products from the report"
                  },
               },
               "required": ["rows"],
               "additionalProperties": False
           }
       }


TOOL_SCHEMAS =  [
    make_schema("generate_report", "Generate a report of `rows` products. Return the report as dictionary."),
    make_calculate_inventory_schema("calculate_inventory_value", "Calculate the total value of all available inventory from a report result dictionary (with products stock and price) generated previously.")
]

class ReportTools(BaseToolSet):
    @override
    def get_tools(self) -> dict:
        return TOOLS
    @override
    def get_tool_schemas(self) -> list:
        return TOOL_SCHEMAS
    @override
    def validate_arguments(self, args):
        if not set(args) < {"rows", "result", "report"}: 
            raise ValueError(f"Expected argument rows or result or report but received {set(args)}")

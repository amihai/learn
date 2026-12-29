from typing import override
from tools_base import BaseToolSet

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
    make_schema("generate_report", "Generate a report of `rows` products."),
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
        if set(args) != {"rows"}:
            raise ValueError("Expected argument rows")

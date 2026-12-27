import json

class BaseToolSet:
    def get_tools(self) -> dict:
        pass
    def get_tool_schemas(self) -> list:
        pass
    def validate_arguments(self, args):
        pass
    def validate_result(self, result):
        pass
    def execute_tool(self, name, arguments):
        if name not in self.get_tools():
            return {
                "ok": False,
                "error": f"Unknown tool: {name}"
            }
        try:
            args = json.loads(arguments)
            if not isinstance(args, dict):
                raise ValueError("Expected and Object")
            self.validate_arguments(args)
            result = self.get_tools()[name](**args)
            self.validate_result(result)
            return {
                "ok": True,
                "result": result
            }
        except Exception as e:
            return {
                "ok": False,
                "error": str(e)
            }

class ToolSelector:
    def __init__(self, schemas, categories):
        self.schemas = schemas 
        self.categories = categories

    def select(self, category_names):
        allowed = set()
        for category in category_names:
            allowed.update(self.categories.get(category, []))

        return [schema for schema in self.schemas if schema["name"] in allowed]



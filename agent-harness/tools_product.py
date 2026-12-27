from typing import override
from tools_base import BaseToolSet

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


TOOL_SCHEMAS = [
    make_product_schema("get_product_stock", "Get the stock of the product"),
    make_product_schema("get_product_price", "Get the price of the product")
]

class ProductTools(BaseToolSet):
    @override
    def get_tools(self) -> dict:
        return TOOLS
    @override
    def get_tool_schemas(self) -> list:
        return TOOL_SCHEMAS
    @override
    def validate_arguments(self, args):
        if set(args) != {"product"}:
            raise ValueError("Expected argument product")
        if type(args["product"]) != str:
            raise ValueError("Expected argument product of type str")

KNOWLEDGE = {
    "purchase": """
    Purchases above EUR 5,000 require
    manager approval.
    """,

    "discount": """
    Standard discounts cannot exceed 15%
    without additional approval.
    """,

    "shipping": """
    Orders above EUR 500 qualify
    for free standard shipping.
    """
}

def retrieve_knowledge(goal):
    goal = goal.lower()
    return [
        {"topic": key, "content": value} for key, value in KNOWLEDGE.items() if key in goal
    ]

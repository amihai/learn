from agent import Agent
from model import OpenAIModel


def main():
    model = OpenAIModel()
    
    agent = Agent(model=model, max_steps=10)
    
    while True:
        goal = input("\nEnter objective:")
        if goal.lower() in ("exit", "quit"):
            break
        try:
            result = agent.run(goal)
            print(f"\nFinal result is: {result}")
        except Exception as e:
            print("\nAgent failed:", e)

if __name__ == "__main__":
    main()

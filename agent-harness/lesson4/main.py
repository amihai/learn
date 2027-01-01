from agent import Agent
from model import OpenAIModel


def main():
    model = OpenAIModel()
    
    agent = Agent(model=model, max_steps=20)
    
    while True:
        command = input("\nagent> ").strip()
        if command in ("exit", "quit"):
            break
        if command == "sessions":
            for session in agent.storage.list_sessions():
                print(
                    session["session_id"],
                    session["status"],
                    session["updated_at"]
                )
            continue
        try:
            if command.startswith("resume "):
                session_id = command.split(maxsplit=1)[1]
                result = agent.resume(session_id)
            else:
                result = agent.run(command)
            print(f"\nResult:", result)
        except Exception as exc:
            print("Error:", exc) 

if __name__ == "__main__":
    main()

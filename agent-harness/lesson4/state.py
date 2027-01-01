from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

def now():
    return datetime.now(timezone.utc).isoformat()


def serialize_history(history):
    return [
        item.model_dump(mode="json", exclude_none=True) if hasattr(item, "model_dump") else item
        for item in history
    ]

@dataclass
class AgentState:
    goal: str   
    session_id:str = field(default_factory=lambda: str(uuid4()))
    status: str = "created"
    step: int = 0
    history: list = field(default_factory=list)
    final_answer:str | None = None
    error: str | None = None
    created_at: str = field(default_factory=now)
    updated_at: str = field(default_factory=now) 


if __name__ == "__main__":
    state = AgentState(goal="Analyze product inventory")
    print(state.session_id)
    print(state.status)
    print(state.step)
    print(state)

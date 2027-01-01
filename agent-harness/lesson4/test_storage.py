from storage import Storage
from state import AgentState

storage = Storage()

state = AgentState(goal="Calculate inventory value")
state.status = "running"
state.step = 3
storage.save(state)

restored = storage.load(state.session_id)

assert restored.goal == state.goal
assert restored.step == 3
assert restored.status == "running"
print("Persistence test passed")
print(restored)

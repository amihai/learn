import sqlite3
import json

from pathlib import Path
from dataclasses import asdict
from contextlib import contextmanager
from state import AgentState, now

class Storage:
    def __init__(self, path="data/agent.db"):
        self.path = path
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    @contextmanager
    def connect(self):
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    def initialize(self):
        with self.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS sessions (
                    session_id TEXT PRIMARY KEY,
                    status TEXT NOT NULL,
                    state_json TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
    
    def save(self, state):
        state.updated_at = now()
        payload = json.dumps(asdict(state), ensure_ascii=False)

        with self.connect() as conn:
            conn.execute(
                """
                INSERT INTO sessions (
                    session_id,
                    status,
                    state_json,
                    updated_at
                )
                VALUES (?, ?, ?, ?)

                ON CONFLICT(session_id)
                DO UPDATE SET
                    status = excluded.status,
                    state_json = excluded.state_json,
                    updated_at = excluded.updated_at
            """,
                (state.session_id, state.status, payload, state.updated_at)
            )
    def load(self, session_id):
        with self.connect() as conn:
            row = conn.execute("""
                SELECT state_json
                FROM sessions
                WHERE session_id = ?
            """, (session_id,)).fetchone()
        if row is None:
            raise KeyError("Session not found")
        return AgentState(**json.loads(row["state_json"]))

    def list_sessions(self):
        with self.connect() as conn:
            rows = conn.execute("""
                SELECT session_id, status, updated_at
                FROM sessions
                ORDER BY updated_at DESC
            """).fetchall()
        return [dict(row) for row in rows]


if __name__ == "__main__":
    s1 = AgentState("Make something 1")
    s2 = AgentState("Make something 2")
    storage = Storage()
    storage.save(s1)
    storage.save(s2)
    s1_back = storage.load(s1.session_id)
    all_sessions = storage.list_sessions()
    print("s1", s1)
    print("s2", s2)
    print("s1_back", s1_back)
    print("all_sessions", all_sessions)

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "apex_memory.db"


class MemoryService:
    """Manages persistent chat history and user-approved memories using SQLite."""

    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fact TEXT NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            conn.commit()

    # --- Conversation History ---
    def save_message(self, role: str, content: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO messages (role, content) VALUES (?, ?)",
                (role, content),
            )
            conn.commit()

    def load_messages(self, limit: int = 50) -> list[dict[str, str]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT role, content FROM"
                "(SELECT id, role, content FROM messages ORDER BY id DESC LIMIT ?) "
                "ORDER BY id ASC",
                (limit,),
            ).fetchall()
        return [{"role": row["role"], "content": row["content"]} for row in rows]

    def clear_messages(self) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM messages")
            conn.commit()

    # --- User-Approved Memories ---
    def add_memory(self, fact: str) -> bool:
        clean = fact.strip()
        if not clean:
            return False
        try:
            with self._connect() as conn:
                conn.execute("INSERT INTO memories (fact) VALUES (?)", (clean,))
                conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False  # Duplicate fact

    def get_memories(self) -> list[dict[str, str | int]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, fact FROM memories ORDER BY id DESC"
            ).fetchall()
        return [{"id": row["id"], "fact": row["fact"]} for row in rows]

    def delete_memory(self, memory_id: int) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
            conn.commit()

    def format_memories_for_prompt(self) -> str:
        memories = self.get_memories()
        if not memories:
            return ""
        lines = "\n".join(f"- {m['fact']}" for m in memories)
        return f"\n\nUSR-APPROVED LONG-TERM MEMORIES:\n{lines}"

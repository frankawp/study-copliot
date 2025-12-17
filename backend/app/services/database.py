import aiosqlite
import json
from datetime import datetime
from pathlib import Path
from typing import Optional

from app.config import settings


DATABASE_PATH = Path("./learning_agent.db")


async def init_database():
    """Initialize the SQLite database with required tables."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id TEXT PRIMARY KEY,
                document_url TEXT,
                document_title TEXT,
                document_content TEXT,
                plan_json TEXT,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                topic_id TEXT,
                status TEXT,
                started_at TEXT,
                completed_at TEXT,
                time_spent_seconds INTEGER DEFAULT 0,
                FOREIGN KEY (session_id) REFERENCES sessions(id),
                UNIQUE(session_id, topic_id)
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS quiz_results (
                id TEXT PRIMARY KEY,
                session_id TEXT,
                quiz_json TEXT,
                answers_json TEXT,
                score REAL,
                created_at TEXT,
                FOREIGN KEY (session_id) REFERENCES sessions(id)
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,
                content TEXT,
                created_at TEXT,
                FOREIGN KEY (session_id) REFERENCES sessions(id)
            )
        """)

        await db.commit()


class SessionRepository:
    """Repository for managing learning sessions."""

    async def create(self, session_id: str, document_url: str, document_title: str, document_content: str) -> dict:
        """Create a new learning session."""
        now = datetime.now().isoformat()
        async with aiosqlite.connect(DATABASE_PATH) as db:
            await db.execute(
                """
                INSERT INTO sessions (id, document_url, document_title, document_content, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (session_id, document_url, document_title, document_content, now, now)
            )
            await db.commit()

        return {
            "id": session_id,
            "document_url": document_url,
            "document_title": document_title,
            "created_at": now
        }

    async def get(self, session_id: str) -> Optional[dict]:
        """Get a session by ID."""
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM sessions WHERE id = ?",
                (session_id,)
            ) as cursor:
                row = await cursor.fetchone()
                if row:
                    return dict(row)
        return None

    async def update_plan(self, session_id: str, plan: dict) -> bool:
        """Update the learning plan for a session."""
        now = datetime.now().isoformat()
        async with aiosqlite.connect(DATABASE_PATH) as db:
            await db.execute(
                """
                UPDATE sessions SET plan_json = ?, updated_at = ?
                WHERE id = ?
                """,
                (json.dumps(plan, ensure_ascii=False), now, session_id)
            )
            await db.commit()
        return True

    async def list_sessions(self, limit: int = 10) -> list[dict]:
        """List recent sessions."""
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT id, document_url, document_title, created_at FROM sessions ORDER BY created_at DESC LIMIT ?",
                (limit,)
            ) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]


class ProgressRepository:
    """Repository for managing learning progress."""

    async def update(self, session_id: str, topic_id: str, status: str) -> bool:
        """Update progress for a topic."""
        now = datetime.now().isoformat()
        async with aiosqlite.connect(DATABASE_PATH) as db:
            started_at = now if status == "in_progress" else None
            completed_at = now if status == "completed" else None

            await db.execute(
                """
                INSERT INTO progress (session_id, topic_id, status, started_at, completed_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(session_id, topic_id) DO UPDATE SET
                    status = excluded.status,
                    started_at = COALESCE(progress.started_at, excluded.started_at),
                    completed_at = excluded.completed_at
                """,
                (session_id, topic_id, status, started_at, completed_at)
            )
            await db.commit()
        return True

    async def get_session_progress(self, session_id: str) -> list[dict]:
        """Get all progress records for a session."""
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM progress WHERE session_id = ?",
                (session_id,)
            ) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def update_time_spent(self, session_id: str, topic_id: str, seconds: int) -> bool:
        """Update time spent on a topic."""
        async with aiosqlite.connect(DATABASE_PATH) as db:
            await db.execute(
                """
                UPDATE progress SET time_spent_seconds = time_spent_seconds + ?
                WHERE session_id = ? AND topic_id = ?
                """,
                (seconds, session_id, topic_id)
            )
            await db.commit()
        return True


class QuizRepository:
    """Repository for managing quiz results."""

    async def save_result(self, quiz_id: str, session_id: str, quiz: dict, answers: dict, score: float) -> bool:
        """Save a quiz result."""
        now = datetime.now().isoformat()
        async with aiosqlite.connect(DATABASE_PATH) as db:
            await db.execute(
                """
                INSERT INTO quiz_results (id, session_id, quiz_json, answers_json, score, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (quiz_id, session_id, json.dumps(quiz, ensure_ascii=False), json.dumps(answers), score, now)
            )
            await db.commit()
        return True

    async def get_session_results(self, session_id: str) -> list[dict]:
        """Get all quiz results for a session."""
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM quiz_results WHERE session_id = ? ORDER BY created_at DESC",
                (session_id,)
            ) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]


class ChatRepository:
    """Repository for managing chat history."""

    async def save_message(self, session_id: str, role: str, content: str) -> bool:
        """Save a chat message."""
        now = datetime.now().isoformat()
        async with aiosqlite.connect(DATABASE_PATH) as db:
            await db.execute(
                """
                INSERT INTO chat_history (session_id, role, content, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (session_id, role, content, now)
            )
            await db.commit()
        return True

    async def get_history(self, session_id: str, limit: int = 50) -> list[dict]:
        """Get chat history for a session."""
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT role, content, created_at FROM chat_history WHERE session_id = ? ORDER BY created_at DESC LIMIT ?",
                (session_id, limit)
            ) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in reversed(rows)]


session_repo = SessionRepository()
progress_repo = ProgressRepository()
quiz_repo = QuizRepository()
chat_repo = ChatRepository()

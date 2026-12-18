from .db import get_connection


class TaskRepository:
    def init_table(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS tasks (
                        id SERIAL PRIMARY KEY,
                        title VARCHAR(200) NOT NULL,
                        status VARCHAR(30) NOT NULL DEFAULT 'pending',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                    """
                )
            conn.commit()

    def list_tasks(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, title, status, created_at FROM tasks ORDER BY id DESC;"
                )
                rows = cur.fetchall()
        return [
            {"id": r[0], "title": r[1], "status": r[2], "created_at": r[3]}
            for r in rows
        ]

    def create_task(self, title: str):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO tasks (title, status) VALUES (%s, 'pending');",
                    (title,),
                )
            conn.commit()

    def toggle_task(self, task_id: int):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    UPDATE tasks
                    SET status = CASE WHEN status = 'pending' THEN 'done' ELSE 'pending' END
                    WHERE id = %s;
                    """,
                    (task_id,),
                )
            conn.commit()

    def delete_task(self, task_id: int):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM tasks WHERE id = %s;", (task_id,))
            conn.commit()

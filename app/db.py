import os
import psycopg

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "tasks_db"),
        user=os.getenv("DB_USER", "tasks_user"),
        password=os.getenv("DB_PASSWORD", ""),
    )


import os


def get_connection():
    import psycopg

    return psycopg.connect(os.environ["DATABASE_URL"])


def init_db():
    with get_connection() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS visits "
            "(id SERIAL PRIMARY KEY, at TIMESTAMPTZ DEFAULT now())"
        )


def record_visit() -> int:
    with get_connection() as conn:
        conn.execute("INSERT INTO visits DEFAULT VALUES")
        row = conn.execute("SELECT count(*) FROM visits").fetchone()
    return row[0]

import sqlite3
import time


DB_FILE = "prpilot.db"


def _conn():

    conn = sqlite3.connect(DB_FILE)

    conn.row_factory = sqlite3.Row

    return conn


def init():

    with _conn() as connection:

        connection.execute(

            """
            CREATE TABLE IF NOT EXISTS reviews (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                repo TEXT,

                pr INTEGER,

                comments_posted INTEGER,

                duration_s REAL,

                model TEXT,

                created_at REAL

            )
            """

        )


def save_review(
    repo,
    pr,
    comments_posted,
    duration_s,
    model
):

    with _conn() as connection:

        connection.execute(

            """
            INSERT INTO reviews
            (
                repo,
                pr,
                comments_posted,
                duration_s,
                model,
                created_at
            )

            VALUES (?, ?, ?, ?, ?, ?)
            """,

            (
                repo,
                pr,
                comments_posted,
                duration_s,
                model,
                time.time()
            )

        )


def stats() -> dict:

    with _conn() as connection:

        totals = connection.execute(

            """
            SELECT

                COUNT(*) AS prs,

                COALESCE(
                    SUM(comments_posted), 0
                ) AS comments,

                COALESCE(
                    AVG(duration_s), 0
                ) AS avg_seconds

            FROM reviews
            """

        ).fetchone()

        recent = connection.execute(

            """
            SELECT
                repo,
                pr,
                comments_posted,
                duration_s

            FROM reviews

            ORDER BY id DESC

            LIMIT 10
            """

        ).fetchall()

    return {
        **dict(totals),

        "recent": [
            dict(row)
            for row in recent
        ]
    }
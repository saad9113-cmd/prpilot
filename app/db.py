import os
import time
import psycopg
from psycopg.rows import dict_row

def _conn():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)

def init():
    if not os.getenv("DATABASE_URL"):
        return  # lets your tests run without a database
    with _conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS reviews (
            id SERIAL PRIMARY KEY, repo TEXT, pr INTEGER,
            comments_posted INTEGER, duration_s DOUBLE PRECISION,
            model TEXT, created_at DOUBLE PRECISION)""")

def save_review(repo, pr, comments_posted, duration_s, model):
    with _conn() as c:
        c.execute(
            "INSERT INTO reviews (repo, pr, comments_posted, duration_s, model, created_at) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (repo, pr, comments_posted, duration_s, model, time.time()))

def stats():
    with _conn() as c:
        totals = c.execute(
            "SELECT COUNT(DISTINCT (repo, pr)) AS prs, "
            "COALESCE(SUM(comments_posted), 0) AS comments, "
            "COALESCE(AVG(duration_s), 0) AS avg_seconds FROM reviews").fetchone()
        recent = c.execute(
            "SELECT repo, pr, comments_posted, duration_s FROM reviews "
            "ORDER BY id DESC LIMIT 10").fetchall()
    return {**totals, "recent": recent}
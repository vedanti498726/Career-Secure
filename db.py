import sqlite3
from datetime import datetime

DATABASE = "database/careersecure.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            prediction TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            ai_analysis TEXT,
            created_at TEXT NOT NULL
        )
    """)

    # Add ai_analysis column to an existing database if it does not exist
    try:
        cursor.execute("""
            ALTER TABLE predictions
            ADD COLUMN ai_analysis TEXT
        """)
    except sqlite3.OperationalError:
        pass

    # Add username column to an existing database if it does not exist
    try:
        cursor.execute("""
            ALTER TABLE predictions
            ADD COLUMN username TEXT
        """)
    except sqlite3.OperationalError:
        pass


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            job_title TEXT NOT NULL,
            company TEXT,
            job_url TEXT,
            status TEXT NOT NULL,
            applied_date TEXT,
            created_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            username TEXT PRIMARY KEY,
            email_notifications INTEGER DEFAULT 1,
            gemini_analysis INTEGER DEFAULT 1
        )
    """)

    conn.commit()
    conn.close()


def save_prediction(username, title, description, prediction, risk_score, ai_analysis):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO predictions
            (username, title, description, prediction, risk_score, ai_analysis, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            username,
            title,
            description,
            prediction,
            risk_score,
            ai_analysis,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
    finally:
        conn.close()


def save_application(username, job_title, company, job_url, status, applied_date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications
        (username, job_title, company, job_url, status, applied_date, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        username,
        job_title,
        company,
        job_url,
        status,
        applied_date,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

def get_settings(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT email_notifications, gemini_analysis
        FROM settings
        WHERE username = ?
    """, (username,))

    settings = cursor.fetchone()

    if settings is None:
        cursor.execute("""
            INSERT INTO settings
            (username, email_notifications, gemini_analysis)
            VALUES (?, ?, ?)
        """, (username, 1, 1))

        conn.commit()
        settings = (1, 1)

    conn.close()

    return settings


def update_settings(username, email_notifications, gemini_analysis):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO settings
        (username, email_notifications, gemini_analysis)
        VALUES (?, ?, ?)
    """, (
        username,
        email_notifications,
        gemini_analysis
    ))

    conn.commit()
    conn.close()

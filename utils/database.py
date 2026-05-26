import sqlite3
import os

from datetime import datetime


# =====================================
# DATABASE PATH
# =====================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATABASE_FOLDER = os.path.join(
    BASE_DIR,
    "database"
)

# Automatically create database folder
os.makedirs(
    DATABASE_FOLDER,
    exist_ok=True
)

DATABASE_PATH = os.path.join(
    DATABASE_FOLDER,
    "health_triage.db"
)


# =====================================
# CONNECT DATABASE
# =====================================

def connect_db():

    connection = sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )

    return connection


# =====================================
# CREATE TABLE
# =====================================

def create_table():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS reports (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            report_text TEXT,

            cleaned_text TEXT,

            severity INTEGER,

            verdict TEXT,

            confidence INTEGER,

            location TEXT,

            timestamp TEXT
        )
        """
    )

    connection.commit()

    connection.close()


# =====================================
# SAVE REPORT
# =====================================

def save_report(data):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO reports (

            report_text,
            cleaned_text,
            severity,
            verdict,
            confidence,
            location,
            timestamp

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (

            data["report_text"],
            data["cleaned_text"],
            data["severity"],
            data["verdict"],
            data["confidence"],
            data["location"],
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

    connection.commit()

    connection.close()


# =====================================
# FETCH REPORTS
# =====================================

def fetch_reports():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM reports
        ORDER BY id DESC
        """
    )

    reports = cursor.fetchall()

    connection.close()

    return reports


# =====================================
# CLEAR REPORTS
# =====================================

def clear_reports():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM reports"
    )

    connection.commit()

    connection.close()
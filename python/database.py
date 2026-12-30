import sqlite3
from pathlib import Path
from datetime import datetime


#Locate the file path of the benchmark.db file
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "Database"
DATABASE_PATH = DATABASE_DIR / "benchmark.db"

def save_laptop_info(run_id, specs):
    """Save laptop specifications for a benchmark run."""

    connection = get_database_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO laptop_info (
                run_id,
                os_version,
                operating_system,
                processor,
                cpu_counts,
                python_version,
                benchmark_id,
                cpu_model,
                ram_size,
                gpu_model
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                run_id,
                specs.get("os_version"),
                specs.get("operating_system"),
                specs.get("processor"),
                specs.get("cpu_counts"),
                specs.get("python_version"),
                run_id,
                specs.get("cpu_model", "Unknown"),
                specs.get("ram_size", "Unknown"),
                specs.get("gpu_model", "Unknown"),
            ),
        )
        connection.commit()
        return cursor.lastrowid
    except (sqlite3.Error, KeyError, TypeError, ValueError):
        connection.rollback()
        raise
    finally:
        connection.close()


def get_database_connection():
    """Establish a connection to the SQLite database."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)  # Ensure the database directory exists
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA  foreign_keys = ON")
    return connection


def initialize_database():
    """Create the benchmark tables if they do not exist."""

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS benchmark_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            benchmark_type TEXT NOT NULL,
            target_value INTEGER,
            run_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS algorithm_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            benchmark_id INTEGER NOT NULL,
            algorithm_name TEXT NOT NULL,
            execution_time REAL NOT NULL,
            FOREIGN KEY (benchmark_id) REFERENCES benchmark_results(id) ON DELETE CASCADE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS laptop_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id INTEGER NOT NULL UNIQUE,
            os_version TEXT,
            operating_system TEXT,
            processor TEXT,
            cpu_counts INTEGER,
            python_version TEXT,
            benchmark_id INTEGER NOT NULL,
            cpu_model TEXT NOT NULL,
            ram_size TEXT NOT NULL,
            gpu_model TEXT NOT NULL,
            FOREIGN KEY (benchmark_id) REFERENCES benchmark_results(id) ON DELETE CASCADE
        ) 
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully.")



def save_benchmark_run(benchmark_type, results, target=None):
    """Save one benchmark run and its algorithm results."""
    connection = get_database_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """ 
            INSERT INTO benchmark_results (benchmark_type, target_value, run_date)
            VALUES (?, ?, ?)
            """,
            (
                benchmark_type,
                target,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        run_id = cursor.lastrowid

        for result in results:
            cursor.execute(
                """
                INSERT INTO algorithm_results
                    (benchmark_id, algorithm_name, execution_time)
                VALUES (?, ?, ?)
                """,
                (
                    run_id,
                    result["algorithm_name"],
                    result["execution_time"],
                ),
            )

        connection.commit()
        return run_id
    except (sqlite3.Error, KeyError, TypeError, ValueError):
        connection.rollback()
        raise
    finally:
        connection.close()


def get_recent_runs(limit=10):
    """Retrieve the most recent benchmark runs."""
    connection = get_database_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT id, benchmark_type, target_value, run_date
            FROM benchmark_results
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        )
        return cursor.fetchall()
    finally:
        connection.close()


def get_run_results(run_id):
    """Retrieve algorithm results for one benchmark run."""
    connection = get_database_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT algorithm_name, execution_time
            FROM algorithm_results
            WHERE benchmark_id = ?
            """,
            (run_id,),
        )
        return cursor.fetchall()
    finally:
        connection.close()


def get_laptop_info(run_id):
    """Retrive laptop specification for a benchmark run."""

    connection = get_database_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT
                operating_system,
                os_version,
                cpu_counts,
                python_version,
                cpu_model,
                ram_size,
                gpu_model
            FROM laptop_info
            WHERE run_id = ?
            """,
            (run_id,),
        )
        return cursor.fetchone()
    finally:
        connection.close()

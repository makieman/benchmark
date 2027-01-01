import sqlite3
from pathlib import Path
from datetime import datetime


#Locate the file path of the benchmark.db file
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "Database"
DATABASE_PATH = DATABASE_DIR / "benchmark.db"

def _insert_laptop_info(cursor, benchmark_id, specs):
    cursor.execute(
        """
        INSERT INTO laptop_info (
            benchmark_id,
            os_version,
            operating_system,
            processor,
            cpu_counts,
            python_version,
            cpu_model,
            ram_size,
            gpu_model
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            benchmark_id,
            specs.get("os_version"),
            specs.get("operating_system"),
            specs.get("processor"),
            specs.get("cpu_counts"),
            specs.get("python_version"),
            specs.get("cpu_model", "Unknown"),
            specs.get("ram_size", "Unknown"),
            specs.get("gpu_model", "Unknown"),
        ),
    )


def save_laptop_info(benchmark_id, specs):
    """Save laptop specifications for a benchmark run."""

    connection = get_database_connection()
    try:
        cursor = connection.cursor()
        _insert_laptop_info(cursor, benchmark_id, specs)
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
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def _create_laptop_info_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS laptop_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            os_version TEXT,
            operating_system TEXT,
            processor TEXT,
            cpu_counts INTEGER,
            python_version TEXT,
            benchmark_id INTEGER NOT NULL UNIQUE,
            cpu_model TEXT NOT NULL,
            ram_size TEXT NOT NULL,
            gpu_model TEXT NOT NULL,
            FOREIGN KEY (benchmark_id) REFERENCES benchmark_results(id) ON DELETE CASCADE
        )
    """)


def initialize_database():
    """Create the benchmark tables if they do not exist."""

    connection = get_database_connection()
    try:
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

        _create_laptop_info_table(cursor)
        columns = {
            row["name"]
            for row in cursor.execute("PRAGMA table_info(laptop_info)")
        }
        if "run_id" in columns:
            cursor.execute("ALTER TABLE laptop_info RENAME TO laptop_info_legacy")
            _create_laptop_info_table(cursor)
            cursor.execute("""
                INSERT INTO laptop_info (
                    id, os_version, operating_system, processor, cpu_counts,
                    python_version, benchmark_id, cpu_model, ram_size, gpu_model
                )
                SELECT
                    id, os_version, operating_system, processor, cpu_counts,
                    python_version, benchmark_id, cpu_model, ram_size, gpu_model
                FROM laptop_info_legacy
            """)
            cursor.execute("DROP TABLE laptop_info_legacy")

        connection.commit()
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()

    print("Database initialized successfully.")



def save_benchmark_run(benchmark_type, results, target=None, specs=None):
    """Save one benchmark run, its algorithm results, and optional laptop specs."""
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

        if specs is not None:
            _insert_laptop_info(cursor, run_id, specs)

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
    """Retrieve laptop specifications for a benchmark run."""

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
            WHERE benchmark_id = ?
            """,
            (run_id,),
        )
        return cursor.fetchone()
    finally:
        connection.close()

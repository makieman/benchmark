import sqlite3
import platform
from pathlib import Path
from datetime import datetime


#Locate the file path of the benchmark.db file
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "benchmark.db"


def get_database_connection():
    """Establish a connection to the SQLite database."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)  # Ensure the database directory exists
    connection = sqlite3.connect(DATABASE_PATH)
    return connection
def initialize_database():
    """create the benchmark_results table if it doesn't exist."""

    connection = get_database_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS benchmark_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            benchmark_type TEXT NOT NULL,
            target_value INTEGER,
            run_date TEXT NOT NULL,
        )"""
    )

    #indivisual algorithim results
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS algorithm_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            benchmark_id INTEGER NOT NULL,
            algorithm_name TEXT NOT NULL,
            execution_time REAL NOT NULL,
            FOREIGN KEY (benchmark_id) REFERENCES benchmark_results(id) ON DELETE CASCADE
        )"""
    )

    #Table 3 laptop information
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS laptop_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id INTERGER NOT NULL UNIQUE,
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
        )"""
    )
    connection.commit()
    cursor = connection.cursor()


    try:
        #save the benchmark session 
        cursor.execute("""
            INSERT INTO benchmark_results (benchamrk_type, target_value, run_date) VALUES (?,?,?)"""
            ), (benchmark_type,
                target,
                
                datetime.now().isoform)

        
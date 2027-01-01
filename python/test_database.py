import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "benchmark.db"

        self.database_patch = patch.object(
            database,
            "DATABASE_PATH",
            self.database_path,
        )
        self.directory_patch = patch.object(
            database,
            "DATABASE_DIR",
            Path(self.temp_dir.name),
        )
        self.database_patch.start()
        self.directory_patch.start()
        database.initialize_database()

    def tearDown(self):
        self.directory_patch.stop()
        self.database_patch.stop()
        self.temp_dir.cleanup()

    def test_save_and_retrieve_run_with_laptop_info(self):
        specs = {
            "operating_system": "Windows",
            "os_version": "Test OS",
            "processor": "Test Processor",
            "cpu_counts": 8,
            "python_version": "3.14",
            "cpu_model": "Test CPU",
            "ram_size": "16.00 GB",
            "gpu_model": "Test GPU",
        }
        run_id = database.save_benchmark_run(
            "Searching",
            [
                {"algorithm_name": "Linear Search", "execution_time": 0.001},
                {"algorithm_name": "Binary Search", "execution_time": 0.0001},
            ],
            target=42,
            specs=specs,
        )

        self.assertEqual(
            [tuple(row) for row in database.get_run_results(run_id)],
            [
                ("Linear Search", 0.001),
                ("Binary Search", 0.0001),
            ],
        )
        self.assertEqual(
            tuple(database.get_laptop_info(run_id)),
            (
                "Windows",
                "Test OS",
                8,
                "3.14",
                "Test CPU",
                "16.00 GB",
                "Test GPU",
            ),
        )
        recent = database.get_recent_runs(limit=10)
        self.assertEqual(recent[0]["id"], run_id)
        self.assertEqual(recent[0]["benchmark_type"], "Searching")
        self.assertEqual(recent[0]["target_value"], 42)

    def test_save_laptop_info_retrieves_by_benchmark_id(self):
        run_id = database.save_benchmark_run("Sorting", [])

        laptop_id = database.save_laptop_info(
            run_id,
            {
                "operating_system": "Linux",
                "os_version": "Test Linux",
                "cpu_model": "Test CPU",
                "ram_size": "8.00 GB",
                "gpu_model": "Test GPU",
            },
        )

        self.assertIsInstance(laptop_id, int)
        laptop = database.get_laptop_info(run_id)
        self.assertEqual(laptop["operating_system"], "Linux")
        self.assertEqual(laptop["cpu_model"], "Test CPU")
        with self.assertRaises(sqlite3.IntegrityError):
            database.save_laptop_info(run_id, {})

    def test_failed_laptop_save_rolls_back_the_entire_benchmark_run(self):
        specs = {"cpu_counts": object()}

        with self.assertRaises(sqlite3.ProgrammingError):
            database.save_benchmark_run(
                "Sorting",
                [{"algorithm_name": "Merge Sort", "execution_time": 0.001}],
                specs=specs,
            )

        self.assertEqual(database.get_recent_runs(), [])

    def test_initialize_migrates_duplicate_run_id_column(self):
        run_id = database.save_benchmark_run("Sorting", [])
        connection = database.get_database_connection()
        connection.execute("DROP TABLE laptop_info")
        connection.execute("""
            CREATE TABLE laptop_info (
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
        connection.execute(
            """
            INSERT INTO laptop_info (
                run_id, os_version, operating_system, processor, cpu_counts,
                python_version, benchmark_id, cpu_model, ram_size, gpu_model
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                run_id,
                "Test OS",
                "Windows",
                "Test Processor",
                8,
                "3.14",
                run_id,
                "Test CPU",
                "16 GB",
                "Test GPU",
            ),
        )
        connection.commit()
        connection.close()

        database.initialize_database()

        connection = database.get_database_connection()
        columns = {
            row["name"]
            for row in connection.execute("PRAGMA table_info(laptop_info)")
        }
        connection.close()
        self.assertNotIn("run_id", columns)
        self.assertEqual(
            tuple(database.get_laptop_info(run_id)),
            (
                "Windows",
                "Test OS",
                8,
                "3.14",
                "Test CPU",
                "16 GB",
                "Test GPU",
            ),
        )

    def test_foreign_keys_reject_orphan_laptop_info(self):
        connection = database.get_database_connection()
        cursor = connection.cursor()
        with self.assertRaises(sqlite3.IntegrityError):
            cursor.execute(
                """
                INSERT INTO laptop_info (
                    operating_system, os_version, processor, cpu_counts,
                    python_version, benchmark_id, cpu_model, ram_size, gpu_model
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    "Windows",
                    "Test",
                    "Test",
                    8,
                    "3.14",
                    999,
                    "CPU",
                    "16 GB",
                    "GPU",
                ),
            )
        connection.close()


if __name__ == "__main__":
    unittest.main()

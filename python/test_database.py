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
        run_id = database.save_benchmark_run(
            "Searching",
            [
                {"algorithm_name": "Linear Search", "execution_time": 0.001},
                {"algorithm_name": "Binary Search", "execution_time": 0.0001},
            ],
            target=42,
        )

        laptop_id = database.save_laptop_info(
            run_id,
            {
                "operating_system": "Windows",
                "os_version": "Test OS",
                "processor": "Test Processor",
                "cpu_counts": 8,
                "python_version": "3.14",
                "cpu_model": "Test CPU",
                "ram_size": "16.00 GB",
                "gpu_model": "Test GPU",
            },
        )

        self.assertIsInstance(laptop_id, int)
        self.assertEqual(
            database.get_run_results(run_id),
            [
                ("Linear Search", 0.001),
                ("Binary Search", 0.0001),
            ],
        )
        self.assertEqual(
            database.get_laptop_info(run_id),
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
        self.assertEqual(recent[0][0], run_id)
        self.assertEqual(recent[0][1], "Searching")
        self.assertEqual(recent[0][2], 42)

    def test_foreign_keys_reject_orphan_laptop_info(self):
        connection = database.get_database_connection()
        cursor = connection.cursor()
        with self.assertRaises(sqlite3.IntegrityError):
            cursor.execute(
                """
                INSERT INTO laptop_info (
                    run_id, operating_system, os_version, processor,
                    cpu_counts, python_version, benchmark_id,
                    cpu_model, ram_size, gpu_model
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    999,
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

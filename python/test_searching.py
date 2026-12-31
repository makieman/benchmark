import subprocess
import tempfile
import unittest
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
ENGINE_DIR = PROJECT_DIR / "engine"


class SearchingBenchmarkValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.executable = Path(cls.temp_dir.name) / "searching-test.exe"
        build = subprocess.run(
            [
                "gcc",
                "-Wall",
                "-Wextra",
                "-std=c11",
                str(ENGINE_DIR / "main.c"),
                str(ENGINE_DIR / "sorting.c"),
                str(ENGINE_DIR / "searching.c"),
                str(ENGINE_DIR / "matrix.c"),
                "-o",
                str(cls.executable),
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        cls.build_output = build
        cls.build_failed = build.returncode != 0

    @classmethod
    def tearDownClass(cls):
        cls.temp_dir.cleanup()

    def run_program(self, input_text):
        if self.build_failed:
            self.fail(f"GCC build failed:\n{self.build_output.stderr}")
        return subprocess.run(
            [str(self.executable)],
            input=input_text,
            capture_output=True,
            text=True,
            timeout=120,
        )

    def test_rejects_target_above_maximum(self):
        result = self.run_program("2\n10001\n4\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Invalid target", result.stdout)
        self.assertNotIn("=== Searching Benchmark Results ===", result.stdout)

    def test_rejects_non_numeric_target(self):
        result = self.run_program("2\nabc\n4\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Invalid target", result.stdout)
        self.assertNotIn("=== Searching Benchmark Results ===", result.stdout)


if __name__ == "__main__":
    unittest.main()

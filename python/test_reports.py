import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import reports


class ReportLaptopSpecificationTests(unittest.TestCase):
    def test_history_displays_all_seven_laptop_fields_with_accurate_labels(self):
        laptop = {
            "operating_system": "Windows",
            "os_version": "10.0",
            "cpu_counts": 8,
            "python_version": "3.14",
            "cpu_model": "Example CPU",
            "ram_size": "16.00 GB",
            "gpu_model": "Example GPU",
        }
        output = io.StringIO()

        with (
            patch.object(reports, "get_recent_runs", return_value=[
                (1, "Sorting", None, "2026-12-31T09:00:00")
            ]),
            patch.object(reports, "get_laptop_info", return_value=laptop),
            patch.object(reports, "get_run_results", return_value=[
                ("Merge Sort", 0.001)
            ]),
            redirect_stdout(output),
        ):
            reports.display_benchmark_history()

        text = output.getvalue()
        for label, value in (
            ("Operating System", laptop["operating_system"]),
            ("OS version", laptop["os_version"]),
            ("Logical Processor Count", laptop["cpu_counts"]),
            ("Python Version", laptop["python_version"]),
            ("CPU Model", laptop["cpu_model"]),
            ("RAM", laptop["ram_size"]),
            ("GPU", laptop["gpu_model"]),
        ):
            self.assertIn(f"{label} : {value}", text)

        self.assertLess(
            text.index("Laptop Specifications:"),
            text.index("Algorithm Results:"),
        )

    def test_comparison_rejects_comparing_run_with_itself(self):
        runs = [(1, "Sorting", None, "2026-12-31"), (2, "Sorting", None, "2026-12-30")]
        output = io.StringIO()

        with (
            patch.object(reports, "get_recent_runs", return_value=runs),
            patch("builtins.input", side_effect=["1", "1"]),
            redirect_stdout(output),
        ):
            reports.compare_benchmark_runs()

        self.assertIn("Please select two different runs", output.getvalue())

    def test_comparison_rejects_different_search_targets(self):
        runs = [
            (1, "Searching", 42, "2026-12-31"),
            (2, "Searching", 43, "2026-12-30"),
        ]
        output = io.StringIO()

        with (
            patch.object(reports, "get_recent_runs", return_value=runs),
            patch("builtins.input", side_effect=["1", "2"]),
            redirect_stdout(output),
        ):
            reports.compare_benchmark_runs()

        self.assertIn("same search target", output.getvalue())


if __name__ == "__main__":
    unittest.main()

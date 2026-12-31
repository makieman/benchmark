import platform
import unittest
from unittest.mock import patch

import system_info


class LaptopSpecificationTests(unittest.TestCase):
    def test_collects_windows_hardware_with_unknown_fallbacks(self):
        with (
            patch.object(platform, "system", return_value="Windows"),
            patch.object(platform, "version", return_value="Test OS"),
            patch.object(platform, "processor", return_value="Test Processor"),
            patch.object(platform, "python_version", return_value="3.14"),
            patch.object(system_info.os, "cpu_count", return_value=8),
            patch.object(
                system_info,
                "get_powershell_value",
                side_effect=["Test CPU", "17179869184", "Test GPU"],
            ),
        ):
            specs = system_info.get_laptop_specs()

        self.assertEqual(specs["operating_system"], "Windows")
        self.assertEqual(specs["os_version"], "Test OS")
        self.assertEqual(specs["cpu_counts"], 8)
        self.assertEqual(specs["cpu_model"], "Test CPU")
        self.assertEqual(specs["ram_size"], "16.00 GB")
        self.assertEqual(specs["gpu_model"], "Test GPU")

    def test_missing_hardware_uses_unknown_values(self):
        with (
            patch.object(platform, "system", return_value="Windows"),
            patch.object(platform, "processor", return_value="Test Processor"),
            patch.object(system_info.os, "cpu_count", return_value=None),
            patch.object(system_info, "get_powershell_value", return_value=None),
        ):
            specs = system_info.get_laptop_specs()

        self.assertEqual(specs["cpu_model"], "Test Processor")
        self.assertEqual(specs["ram_size"], "Unknown")
        self.assertEqual(specs["gpu_model"], "Unknown")


if __name__ == "__main__":
    unittest.main()

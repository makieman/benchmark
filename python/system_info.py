import os
import platform
import subprocess


def get_powershell_value(command):
    """Run a PowerShell command and return its output."""
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None

    if result.returncode == 0:
        return result.stdout.strip() or None
    return None


def get_laptop_specs():
    """Collect basic hardware and software specifications."""
    operating_system = platform.system()
    os_version = platform.version()
    processor = platform.processor() or platform.machine()
    cpu_counts = os.cpu_count()
    python_version = platform.python_version()

    if operating_system == "Windows":
        cpu_model = get_powershell_value(
            "(Get-CimInstance Win32_Processor | "
            "Select-Object -ExpandProperty Name)"
        )
        ram_bytes = get_powershell_value(
            "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"
        )
        gpu_model = get_powershell_value(
            "(Get-CimInstance Win32_VideoController | "
            "Select-Object -ExpandProperty Name) -join ', '"
        )
    else:
        cpu_model = None
        ram_bytes = None
        gpu_model = None

    if ram_bytes and ram_bytes.isdigit():
        ram_size = f"{int(ram_bytes) / (1024 ** 3):.2f} GB"
    else:
        ram_size = "Unknown"

    return {
        "operating_system": operating_system,
        "os_version": os_version,
        "processor": processor,
        "cpu_counts": cpu_counts,
        "python_version": python_version,
        "cpu_model": cpu_model or processor or "Unknown",
        "ram_size": ram_size,
        "gpu_model": gpu_model or "Unknown",
    }


if __name__ == "__main__":
    specs = get_laptop_specs()
    print("\n=== BenchLab Laptop Specifications ===")
    for name, value in specs.items():
        print(f"{name.replace('_', ' ').title()}: {value}")

import os
import platform
import re
import subprocess
from pathlib import Path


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


def _get_command_output(command):
    """Run a platform utility and return its output when it succeeds."""
    try:
        result = subprocess.run(
            command,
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


def _read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError:
        return None


def _get_linux_cpu_model():
    cpuinfo = _read_text("/proc/cpuinfo")
    if not cpuinfo:
        return None

    fields = {}
    for line in cpuinfo.splitlines():
        key, separator, value = line.partition(":")
        if separator and key.strip() in ("model name", "Hardware", "Model"):
            fields.setdefault(key.strip(), value.strip())
    return fields.get("model name") or fields.get("Hardware") or fields.get("Model")


def _get_linux_ram_bytes():
    meminfo = _read_text("/proc/meminfo")
    if not meminfo:
        return None

    for line in meminfo.splitlines():
        if line.startswith("MemTotal:"):
            values = line.split()
            if len(values) >= 2:
                try:
                    return int(values[1]) * 1024
                except ValueError:
                    return None
            return None
    return None


def _get_linux_gpu_model():
    output = _get_command_output(["lspci"])
    if not output:
        return None

    models = []
    for line in output.splitlines():
        match = re.search(
            r"(?:VGA compatible controller|3D controller|Display controller):\s*(.+)",
            line,
            re.IGNORECASE,
        )
        if match:
            models.append(match.group(1).strip())
    return ", ".join(models) or None


def _get_system_profiler_value(output, *field_names):
    if not output:
        return None

    for line in output.splitlines():
        field, separator, value = line.strip().partition(":")
        if separator and field.strip() in field_names and value.strip():
            return value.strip()
    return None


def _get_macos_specs():
    cpu_model = _get_command_output(
        ["sysctl", "-n", "machdep.cpu.brand_string"]
    )
    ram_bytes = _get_command_output(["sysctl", "-n", "hw.memsize"])
    hardware_info = None

    if not cpu_model:
        hardware_info = _get_command_output(
            ["system_profiler", "SPHardwareDataType"]
        )
        cpu_model = _get_system_profiler_value(
            hardware_info,
            "Chip",
            "Processor Name",
            "Processor",
        )

    display_info = _get_command_output(
        ["system_profiler", "SPDisplaysDataType"]
    )
    gpu_model = _get_system_profiler_value(display_info, "Chipset Model")
    return cpu_model, ram_bytes, gpu_model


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
    elif operating_system == "Linux":
        cpu_model = _get_linux_cpu_model()
        ram_bytes = _get_linux_ram_bytes()
        gpu_model = _get_linux_gpu_model()
    elif operating_system == "Darwin":
        cpu_model, ram_bytes, gpu_model = _get_macos_specs()
    else:
        cpu_model = None
        ram_bytes = None
        gpu_model = None

    try:
        ram_size = f"{int(ram_bytes) / (1024 ** 3):.2f} GB"
    except (TypeError, ValueError):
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

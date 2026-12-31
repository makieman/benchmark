import json
import re
import subprocess # Run external commands
from pathlib import Path # For handling file paths

#locate the file path of the benchmark.exe file

BASE_DIR  = Path(__file__).resolve().parent.parent
EXECUTABLE  = BASE_DIR / "engine" / "benchmark.exe"

def run_benchmark(choice, target=None):#matrix application does not require a targer number 

    if choice not in (1,2,3,4):
        return "Invalid choice. Please select a number between 1 and 4."
    if choice == 2:
        if isinstance(target, bool) or not isinstance(target, int):
            return "Error: Searching target must be a whole number between 1 and 10000."
        if target < 1 or target > 10000:
            return "Error: Searching target must be between 1 and 10000."

    if not EXECUTABLE.exists():
        return "Error: Benchmark executable not found."
    try: 
        input_data = f"{choice}\n"
        if choice == 2:
            input_data += f"{target}\n"
        input_data += "4\n"
        result = subprocess.run(
            [str(EXECUTABLE), "--json"],
            input=input_data,
            capture_output = True,
            text = True,
            timeout = 60
        )
        if result.returncode != 0:
            return f"Benchmark execution failed:\n{result.stderr}"   
        return result.stdout
    except subprocess.TimeoutExpired:
        return f"Error: Benchamrk took too long"
    except OSError as error:
        return f"Error: Failed to execute benchmark: {error}"
def parse_benchmark_result(output):
    """Extract benchmark results from the C program's text or JSON output."""
    try:
        data = json.loads(output)
    except json.JSONDecodeError:
        data = None

    if isinstance(data, dict):
        return data

    if isinstance(data, list) and all(isinstance(item, dict) for item in data):
        if data and all(
            item.get("benchmark_type") == data[0].get("benchmark_type")
            and "algorithm_name" in item
            and "execution_time" in item
            for item in data
        ):
            parsed = {
                "benchmark_type": data[0]["benchmark_type"],
                "result": [
                    {
                        "algorithm_name": item["algorithm_name"],
                        "execution_time": item["execution_time"],
                    }
                    for item in data
                ],
            }
            if data[0].get("target") is not None:
                parsed["target"] = data[0]["target"]
            return parsed

    json_lines = []
    for line in output.splitlines():
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict):
            json_lines.append(item)
    if json_lines and all(
        item.get("benchmark_type") == json_lines[0].get("benchmark_type")
        and "algorithm_name" in item
        and "execution_time" in item
        for item in json_lines
    ):
        parsed = {
            "benchmark_type": json_lines[0]["benchmark_type"],
            "result": [
                {
                    "algorithm_name": item["algorithm_name"],
                    "execution_time": item["execution_time"],
                }
                for item in json_lines
            ],
        }
        if json_lines[0].get("target") is not None:
            parsed["target"] = json_lines[0]["target"]
        return parsed

    results = []
    benchmark_type = None
    target = None

    if "sorting benchmark results" in output.lower():
        benchmark_type = "Sorting"
        ranking = output.split("Ranking (fastest to slowest)", 1)
        if len(ranking) == 2:
            time_pattern = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
            for line in ranking[1].splitlines():
                match = re.match(
                    rf"^\s*\d+\s+(.+?)\s+({time_pattern})\s+seconds\s*$",
                    line,
                )
                if match:
                    results.append({
                        "algorithm_name": match.group(1).strip(),
                        "execution_time": float(match.group(2)),
                    })

    elif "searching benchmark results" in output.lower():
        benchmark_type = "Searching"
        target_match = re.search(r"^\s*Target:\s*(-?\d+)\s*$", output, re.MULTILINE)
        if target_match:
            target = int(target_match.group(1))
        time_pattern = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
        for line in output.splitlines():
            match = re.match(
                rf"^\s*(Linear Search|Binary Search)\s+"
                rf"(?:Found|Not found)\s+({time_pattern})\s+seconds\s*$",
                line,
                re.IGNORECASE,
            )
            if match:
                results.append({
                    "algorithm_name": match.group(1).title(),
                    "execution_time": float(match.group(2)),
                })

    elif "matrix benchmark" in output.lower():
        benchmark_type = "Matrix"
        time_pattern = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
        match = re.search(
            rf"Average time for matrix multiplication:\s*"
            rf"({time_pattern})\s+seconds",
            output,
            re.IGNORECASE,
        )
        if match:
            results.append({
                "algorithm_name": "Matrix Multiplication",
                "execution_time": float(match.group(1)),
            })

    if benchmark_type is None or not results:
        raise ValueError("Could not parse benchmark results from the output.")

    parsed = {"benchmark_type": benchmark_type, "result": results}
    if target is not None:
        parsed["target"] = target
    return parsed


# Backward-compatible alias for existing scripts.
parse_bechmark_result = parse_benchmark_result

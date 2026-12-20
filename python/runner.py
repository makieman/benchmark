import subprocess # Run external commands
from pathlib import Path # For handling file paths
from runner import run_benchamark # Import the run_benchmark function from runner.py

#locate the file path of the benchmark.exe file

BASE_DIR  = Path(__file__).resolve().parent.parent
EXECUTABLE  = BASE_DIR / "engine" / "benchmark"

def run_benchamark(choice, target=None):#matrix application does not require a targer number 

    if choice not in (1,2,3,4):
        return "Invalid choice. Please select a number between 1 and 4."

    if not EXECUTABLE.exists():
        return "Error: Benchmark executaable not found ."
    try: 
        input_data = f"{choice}\n"
        if choice == 2:
            input_data += f"{target}\n"
        input_data += "4\n"
        result = subprocess.run(
            [str(EXECUTABLE)],
            input=input_data,
            capture_output = True,
            text = True,
            timeout = 60
        )
        return result.stdout 
        if result.returncode != 0:
            return f"Benchmark execution failed:\n{result.stderr}"   
        return result.stdout
    except subprocess.TimeoutExpired:
        return f"Error: Benchamrk took too long"
    except OSError as error:
        return f"Error: Failed to execute benchmark: {error}"

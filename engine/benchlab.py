from pathlib import Path
import subprocess

BASE_DIR = Path(__file__).resolve().parent.parent
EXECUTABLE = BASE_DIR / "engine" /"benchmark.exe"

def run_benchmark(choice):
    # validate the user's
    if not EXECUTABLE.exits():
        return "Error: Benchmark executable not found."
    try:

        #Execute the c benchmark 
result = subprocess.run(
[str(executable)],
input=choice  + "\n4\n",
text=True,
capture_output = True,
)

print(result.stdout)
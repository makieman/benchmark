from pathlib import Path
import subprocess

print("=== BENCHLABS ===\n")
print("1. Sorting Benchmark")
print("2. searching Benchmark")
print("3. Matrix Benchmark")
print("4. Exit")

choice = input ("Select a benchmark: ")
executable = Path(__file__).with_name("benchmark.exe")
result = subprocess.run(
    [str(executable)],
    input=choice  + "\n4\n",
    text=True,
    capture_output = True,
)
 
print(result.stdout)
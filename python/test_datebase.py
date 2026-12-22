from database import (
    get_recent_runs,
    get_run_results,
    initialize_database,
    save_benchmark_run,
)


initialize_database()

results = [
    {"algorithm_name": "Bubble Sort", "execution_time": 0.109700},
    {"algorithm_name": "Insertion Sort", "execution_time": 0.055900},
    {"algorithm_name": "Merge Sort", "execution_time": 0.000450},
]

run_id = save_benchmark_run(benchmark_type="Sorting", results=results)
print(f"\nBenchmark saved. Run: {run_id}")

print("\n=== Benchmark History ===")
for run in get_recent_runs():
    print(run)

print("\n=== Algorithm Results ===")
for result in get_run_results(run_id):
    print(result)

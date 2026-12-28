from database import (
    initialize_database,
    save_benchmark_run
)

from runner import parse_benchmark_result


# Simulate the sorting output produced by the C benchmark.
c_output = """
=== Sorting Benchmark Results ===
Ranking (fastest to slowest)
Rank   Algorithm          Average time
1      Merge Sort         0.001200 seconds
2      Insertion Sort     0.056000 seconds
3      Bubble Sort        0.123000 seconds
"""
#initialize the database
initialize_database()

#parse the output

data = parse_benchmark_result(c_output)

#save the benxhmark runs

if data:
    run_id = save_benchmark_run(
        benchmark_type=data["benchmark_type"],
        results=data["result"]
    )

    print(f"Benchmark run saved with ID: {run_id}")  
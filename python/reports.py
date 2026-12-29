from database import get_recent_runs, get_run_results, get_laptop_info


def display_benchmark_history():
    runs = get_recent_runs()

    print("\n=== BenchLab History ===")

    if not runs:
        print("No benchmark history found.")
        return

    for run in runs:
        run_id, benchmark_type, target, run_date = run

        print(f"\nRun ID: {run_id}")
        print(f"Benchmark: {benchmark_type}")
        print(f"Date: {run_date}")

        if target is not None:
            print(f"Search target: {target}")

        print("\nAlgorithm Results:")
        laptop = get_laptop_info(run_id)

        print("\n Laptop Specifications: ")
        if laptop:
            labels = [
                "Operating System",
                "OS version",
                "CPU Count",
                "Python Model",
                "RAM",
                "GPU"
            ]
            for label, value in zip(labels, laptop):
             
             print(f"{label} : {value}")
        else:
            print("Laptop specification not recorded for this run.")
        results = get_run_results(run_id)

        if not results:
            print("No algorithm results found.")
        else:
            for algorithm, execution_time in results:
                print(f"{algorithm}: {execution_time:.6f} seconds")

        print("-----------------------------")

if __name__ == "__main__":
    display_benchmark_history()

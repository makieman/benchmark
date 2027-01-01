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

        laptop = get_laptop_info(run_id)

        print("\nLaptop Specifications:")
        if laptop:
            labels = [
                ("operating_system", "Operating System"),
                ("os_version", "OS version"),
                ("cpu_counts", "Logical Processor Count"),
                ("python_version", "Python Version"),
                ("cpu_model", "CPU Model"),
                ("ram_size", "RAM"),
                ("gpu_model", "GPU"),
            ]
            for field, label in labels:
                print(f"{label} : {laptop[field]}")
        else:
            print("Laptop specification not recorded for this run.")

        print("\nAlgorithm Results:")
        results = get_run_results(run_id)

        if not results:
            print("No algorithm results found.")
        else:
            for algorithm, execution_time in results:
                print(f"{algorithm}: {execution_time:.6f} seconds")

        print("-----------------------------")


def compare_benchmark_runs():
    runs = get_recent_runs(limit=100)

    if len(runs) < 2:
        print("You need at least two benchmark runs to compare.")
        return

    print("\n=== Available Benchmark Runs ===")

    for run in runs:
        run_id, benchmark_type, target, run_date = run

        print(
            f"Run ID: {run_id} | "
            f"Benchmark: {benchmark_type} | "
            f"Date: {run_date}"
        )

    try:
        first_id = int(input("\nEnter the first Run ID: "))
        second_id = int(input("Enter the second Run ID: "))
    except ValueError:
        print("Please enter valid Run IDs.")
        return

    if first_id == second_id:
        print("Please select two different runs.")
        return

    run_lookup = {run[0]: run for run in runs}

    if first_id not in run_lookup or second_id not in run_lookup:
        print("One or both Run IDs could not be found.")
        return
 
    first_run = run_lookup[first_id]
    second_run = run_lookup[second_id]

    if first_run[1] != second_run[1]:
        print("You can only compare runs of the same benchmark type.")
        return

    if first_run[2] != second_run[2]:
        print("You can only compare runs with the same search target.")
        return

    first_results = dict(get_run_results(first_id))
    second_results = dict(get_run_results(second_id))

    common_algorithms = set(first_results) & set(second_results)

    if not common_algorithms:
        print("No matching algorithm results found.")
        return

    print("\n=== Benchmark Comparison ===")
    print(f"Benchmark: {first_run[1]}")
    print(f"Run {first_id} vs Run {second_id}")
    print(
        "Note: timings are affected by system load and running conditions, "
        "so they are not definitive hardware measurements."
    )

    print("\nAlgorithm          Run 1          Run 2          Difference")

    for algorithm in sorted(common_algorithms):
        time1 = first_results[algorithm]
        time2 = second_results[algorithm]

        if time1 == 0:
            difference = "N/A"
        else:
            percentage = ((time1 - time2) / time1) * 100

            if percentage > 0:
                difference = f"Run 2 faster by {percentage:.2f}%"
            elif percentage < 0:
                difference = f"Run 1 faster by {abs(percentage):.2f}%"
            else:
                difference = "Same performance"

        print(
            f"{algorithm:<18} "
            f"{time1:<14.6f} "
            f"{time2:<14.6f} "
            f"{difference}"
        )


if __name__ == "__main__":
    display_benchmark_history()

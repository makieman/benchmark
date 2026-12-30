from runner import parse_benchmark_result, run_benchmark
from database import initialize_database, save_benchmark_run, save_laptop_info
from reports import compare_benchmark_runs, display_benchmark_history
from system_info import get_laptop_specs


# Function to display the benchmark menu.
def display_menu():
    print("\nBenchmark Menu:")
    print("1. Sorting Benchmark") 
    print("2. Searching Benchmark")
    print("3. Matrix Benchmark")
    print("4. View Benchmark History")
    print("5. Compare Benchmark Runs")
    print("6. Exit")

def main():
    initialize_database()
    while True:
        display_menu()

        choice = input("\nSelect a benchmark: ")
        if choice == "6":
            print("Exiting BenchLab. See you!")
            break
        if choice == "4":
            display_benchmark_history()
            continue
        if choice == "5":
            compare_benchmark_runs()
            continue

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select a number between 1 and 6.")
            continue

        if choice == "2":
            target_input = input("enter a  number between 1 and 10000: ")
            if not target_input.isdigit():
                print("Please enter a valid whole number. ")
                continue
            target = int(target_input)
            if target < 1 or target >10000:
                print("Please enter a number between 1 and 10000.")
                continue
            output = run_benchmark(2, target)

        else:
            output = run_benchmark(int(choice))

        print("\nBenchmark Output:")
        print(output)

        try:
            parsed = parse_benchmark_result(output)
            run_id = save_benchmark_run(
                parsed["benchmark_type"],
                parsed["result"],
                parsed.get("target"),
            )
            save_laptop_info(run_id, get_laptop_specs())
            print(f"\nBenchmark run saved with ID: {run_id}")
        except ValueError as error:
            print(f"Error parsing benchmark output: {error}")


if __name__ == "__main__":
    main()
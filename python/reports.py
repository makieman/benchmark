from database import get_recent_run, get_run_results

def display_benchmark_history():
    runs = get_run_results()

    print("\n===Bechlabs history===")

    if not runs:
        print("No benhmark history found")
        return
    for run in runs:
        run_id, benchmark_type, target, run_date = run 

        print(f"\nRun ID: {run_id}")
        print(f"Date: {run_date}")


        if target is not None:
            print(f"search target {target}")

            print("\nAlgorithim result: ")

            results = get_run_results(run_id)


            for algorithim, execution_time in results:
                print(f"{algorithim}:
                      {execution_time:.6f} seconds")
        print("-------------")

     if__name__ == "__main__":
        display_benchmark_history()

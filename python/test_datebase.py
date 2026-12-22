from database import(
    intialize_database,
    save_benchmark_run,
    get_recent_runs,
)

# 1. intialise database
intialize_database()


# prepare sample benchmark run data
result = [
    {
        "algorithim_name": "Bubble Sort",
        "execution_time": 0.109700
    },
    {
        "algorithim_name": "Insertion Sort",
        "execution_time": 0.055900
    },
    {
        "algorithim_name": "Merge Sort",
        "execution_time": 0.000450
    }
]

# save benchmark run
run_id = save_benchmark_run(benchmark_type="Sorting", results = results)

print("\n Benchmark saved . Run ID: {run_id}")

runs = get_recent_runs()

for run in runs:
    print(run)
#retrive the individual algorithim  

print("\n === Algorithim results ===")

saved_results = get_run-results(run_id)

for result in saved_results:
    print(result)   
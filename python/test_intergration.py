from database import (
    initialize_database,
    save_benchmark_run
)

from runner import parse_benchmark_result


#simulating the output
c_output ="""
{  
       "benchmark_type":"sorting",
       "result":[
       {
         "algorithm_name":"Bubble Sort",
         "execution_time":0.123
       },
       {
        "algorithm_name": "Insertion sort",
        "execution_time": 0.056
       },
       {
           "algorithm_name":"Merge Sort",
           "execution_time":0.
       
       
       ]

}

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
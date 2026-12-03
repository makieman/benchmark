# Architecture

BenchLab has three layers.

| Layer | Role |
|-------|------|
| C engine (`engine/`) | Runs one benchmark, times it, prints one result line per repetition |
| Python controller (`python/`) | Chooses experiments, runs the engine, stores and reports results |
| SQLite (`Database/`) | Stores every result with its machine and compiler flags |

## Engine contract

Command line:

    main.exe <benchmark> <algorithm> <size> <repeats>

Example:

    main.exe sort merge 10000 5

Output: one CSV line per repetition on standard output:

    benchmark,algorithm,size,repetition,time_ms

Example:

    sort,merge,10000,1,1.84

Exit code: 0 on success, 1 on invalid input. Errors go to standard error.

## Benchmark rules

- Every algorithm in a comparison receives identical input (fixed random seed).
- Only the algorithm is timed, never the setup.
- Verify correctness before timing.
- Use the result (for example a checksum) so the compiler cannot remove the work.
- Report the median of the repetitions.

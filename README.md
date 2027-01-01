# BenchLab

BenchLab is a command-line benchmark application 
. It measures sorting, searching, and matrix-multiplication
algorithms, saves the measurements and laptop information in SQLite, and lets
the user review and compare previous runs.

## Problem and Goals

Algorithm explanations often use theoretical complexity rather than measured
execution behavior. BenchLab provides a small, local, reproducible environment
where a user can run several algorithms, store the measurements, and compare
recorded runs without relying on a network service.

The timings are indicators of behavior on the current machine and workload.
They are not definitive hardware benchmarks because operating-system activity,
CPU scheduling, thermal limits, and other running conditions can affect them.

## Features

- Bubble sort, insertion sort, and merge sort benchmarks.
- Linear search and binary search with targets from 1 to 10,000.
- 128 × 128 matrix multiplication.
- Human-readable C output and machine-readable JSON output.
- SQLite persistence of benchmark runs and algorithm results.
- Best-effort laptop information collection on Windows, Linux, and macOS.
- Benchmark history with run ID, benchmark type, date, target, algorithms,
  timings, and laptop specifications.
- Run comparison with incompatible-run validation and percentage differences.
- Standard-library-only Python tests and runtime code.

## Technologies
- Python 3
- SQLite 3
- direct GCC compilation
- Python `unittest`

## Architecture

```text
Python menu (benchlab.py)
       |
        v
Python runner (runner.py)
        |
        v
C benchmark executable (engine/benchmark.exe)
        |
        v
JSON benchmark results
        |
        v
Python parser (runner.py)
        |
        v
SQLite database (Database/benchmark.db)
        |
        v
History and comparisons (reports.py)
```

The C executable performs the work. Python starts it with a choice and optional
search target, reads the executable's JSON output, parses it, and saves the
results. This separation keeps the algorithms and timing code in C while the
menu and database responsibilities remain in Python.

## Important Source Files

### C engine

- `engine/main.c` presents the C menu and dispatches benchmark choices.
- `engine/sorting.c` implements bubble sort, insertion sort, and merge sort.
- `engine/searching.c` implements linear search and binary search.
- `engine/matrix.c` implements 128 × 128 matrix multiplication.
- `engine/Makefile` builds `benchmark.exe`.
- `engine/sorting.c`, `searching.c`, and `matrix.c` use fixed datasets and
  multiple trials. Their averages reduce the influence of a single timing.

### Python application

- `python/benchlab.py` displays the main menu and coordinates benchmark runs.
- `python/runner.py` launches C, validates searching targets, reads output,
  and parses JSON or legacy text.
- `python/database.py` initializes and accesses the SQLite database.
- `python/reports.py` displays history and compares two compatible runs.
- `python/system_info.py` collects operating-system, CPU, memory, GPU, and
  Python version information. It reads Linux CPU and memory data from `/proc`,
  uses `lspci` when available for Linux GPU data, and uses `sysctl` and
  `system_profiler` on macOS. Windows hardware details are queried with
  PowerShell.

## Database Structure

The database contains three tables:

### `benchmark_results`

- `id`: unique benchmark run identifier.
- `benchmark_type`: `Sorting`, `Searching`, or `Matrix`.
- `target_value`: search target, or `NULL` for non-search benchmarks.
- `run_date`: ISO-formatted date and time.

### `algorithm_results`

- `benchmark_id`: foreign key to `benchmark_results.id`.
- `algorithm_name`: the algorithm measured.
- `execution_time`: average execution time in seconds.

Deleting a benchmark run cascades to its algorithm results.

### `laptop_info`

- `benchmark_id`: unique foreign key to `benchmark_results.id`.
- Stores operating system, OS version, processor, logical processor count,
  Python version, CPU model, RAM, and GPU model.

Database initialization creates missing tables without resetting benchmark
history. It migrates the previous duplicate `run_id`/`benchmark_id` laptop
schema to the unique `benchmark_id` relationship.

## How the C Engine Works

Sorting uses arrays containing 10,000 descending values and 20 trials.
Searching uses 10,000 values and searches 1,000 times in each of 10 trials.
Matrix multiplication uses 128 × 128 integer matrices and 10 trials.

The C executable starts with a normal interactive menu or, when passed
`--json`, emits JSON records. This allows the Python application to parse
consistent machine-readable output while preserving the C program's standalone
interactive interface.

## Build and Run

### Windows with GCC

From the project root:

```powershell
Set-Location .\engine
gcc -Wall -Wextra -std=c11 main.c sorting.c searching.c matrix.c -o benchmark.exe
Set-Location ..\python
python .\benchlab.py
```

### Windows with GNU Make

If `make` is installed:

```powershell
Set-Location .\engine
make
make clean
make
Set-Location ..\python
python .\benchlab.py
```

The Python runner expects `engine/benchmark.exe`. The executable must be rebuilt
after C source changes.

## Run Tests

From the project root:

```powershell
python -m unittest discover -s python -p "test_*.py"
```

The suite covers the benchmark runner, database persistence and migration,
platform hardware-information fallbacks, and history reporting. Database tests
use a temporary database and do not modify `Database/benchmark.db`.

## Design Decisions

- C implements computational benchmarks for low-level algorithms.
- Python provides the user interface, process control, and SQLite integration.
- SQLite stores records permanently and is available without a server or
  external package.
- JSON separates C data from explanatory C text.
- Fixed datasets and repeated trials make repeated runs comparable.
- Standard-library modules are used to keep setup and presentation manageable.

## Known Limitations

- Hardware information depends on platform-specific data sources being
  available; GPU details may be unavailable if `lspci`, `system_profiler`, or
  PowerShell queries fail.
- `clock()` timing resolution varies by system.
- Search timing can appear extremely small, especially for binary search.
- Benchmarks cannot isolate the machine from all external activity.
- Sorting, searching, and matrix implementations use integers rather than
  floating-point workloads.

## Future Improvements

- Add high-resolution platform timers.
- Add result charts and summary statistics.
- Add warm-up trials and configurable trial counts.
- Show test confidence and variability.
- Add automated end-to-end menu testing.

## CS50x Presentation Video

Demonstration video: **[add your final CS50x video URL here]**

## TODO

## TODO 1
1. Record a demonstration video that explains and shows the project.
## TODO 2
2. Explain the problem, architecture, database, and a key algorithm in your own
   words.
## TODO 3
3. Confirm that the project is saved in the GitHub repository.
## TODO 4 
4. Add the demonstration video URL to this README and submit it through the
## TODOO 5 
   CS50x submission process.

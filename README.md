# BenchLab

BenchLab is a command-line benchmarking project. Its C program measures sorting,
searching, and matrix-multiplication algorithms. A Python menu runs the C
benchmark, saves results and basic computer information to SQLite, and displays
recent benchmark history.

## Features

- Compare bubble sort, insertion sort, and merge sort.
- Compare linear and binary search for a value from 1 to 10,000.
- Measure matrix multiplication using 128 × 128 matrices.
- Save benchmark results and computer details in `Database/benchmark.db`.
- Review recent saved runs from the Python menu.

## Requirements

- Python 3
- GCC
- GNU Make (on Windows, available through MinGW/MSYS2 or another compatible
  environment)

The Python application uses only the Python standard library.

## Build and run

From the project root, build the C benchmark and start the Python application:

```powershell
Set-Location .\engine
make
Set-Location ..\python
python .\benchlab.py
```

The Python runner expects the compiled executable at
`engine/benchmark.exe`, so build it before starting the Python application.
Choose a benchmark from the menu. For searching, enter a target between 1 and
10,000. Choose **View Benchmark History** to see saved runs.

## Run tests

From the `python` directory:

```powershell
python -m unittest test_runner.py
```

## Project structure

```text
Database/
  benchmark.db       SQLite database for benchmark history
  schema.sql         Database table definitions
engine/
  main.c             C benchmark menu and result output
  sorting.c          Sorting benchmark implementations
  searching.c        Linear and binary search benchmarks
  matrix.c           Matrix multiplication benchmark
  Makefile           Builds engine/benchmark.exe
python/
  benchlab.py        Python command-line menu
  runner.py          Runs the C executable and parses its output
  database.py        Initializes and accesses the SQLite database
  reports.py         Displays saved benchmark history
  system_info.py     Collects computer information for saved runs
```

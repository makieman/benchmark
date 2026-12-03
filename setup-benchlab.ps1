# BenchLab project setup
# Creates any missing folders and starter files. Existing files are never overwritten.
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File .\setup-benchlab.ps1

$Root = $PSScriptRoot
if (-not $Root) { $Root = (Get-Location).Path }

function New-IfMissing($RelPath, $Content) {
    $Path = Join-Path $Root $RelPath
    if (Test-Path $Path) { Write-Host "skip     $RelPath"; return }
    $Dir = Split-Path $Path -Parent
    if (-not (Test-Path $Dir)) { New-Item -ItemType Directory -Path $Dir | Out-Null }
    Set-Content -Path $Path -Value $Content -Encoding ascii
    Write-Host "created  $RelPath"
}

function Header($Name, $Todo) {
    $Guard = "$($Name.ToUpper())_H"
    return "#ifndef $Guard`r`n#define $Guard`r`n`r`n/* TODO: $Todo */`r`n`r`n#endif`r`n"
}

function CStub($Name) {
    return "#include `"$Name.h`"`r`n`r`n/* TODO: implement */`r`n"
}

# ---------- C engine ----------
New-IfMissing "engine\sorting.h"   (Header "sorting"   "declare bubble_sort, insertion_sort, merge_sort")
New-IfMissing "engine\searching.h" (Header "searching" "declare linear_search, binary_search")
New-IfMissing "engine\matrix.h"    (Header "matrix"    "declare matrix allocation and multiplication")
New-IfMissing "engine\timer.h"     (Header "timer"     "declare the high-resolution timer functions")
New-IfMissing "engine\sorting.c"   (CStub "sorting")
New-IfMissing "engine\searching.c" (CStub "searching")
New-IfMissing "engine\matrix.c"   (CStub "matrix")
New-IfMissing "engine\timer.c"    (CStub "timer")

# ---------- Python controller ----------
New-IfMissing "python\runner.py" @'
"""Runs the C engine for each benchmark and parses its output lines."""

# TODO: call engine\main.exe with subprocess and parse the CSV line it prints.
'@

New-IfMissing "python\database.py" @'
"""Creates the SQLite database from Database\schema.sql and stores results."""

# TODO: create benchmarks.db, insert results, query them.
'@

New-IfMissing "python\reports.py" @'
"""Builds comparison tables and charts from the stored results."""

# TODO: query the database and produce tables and plots.
'@

# ---------- Database ----------
New-IfMissing "Database\schema.sql" @'
-- BenchLab schema (first draft)

CREATE TABLE IF NOT EXISTS machines (
    id    INTEGER PRIMARY KEY,
    cpu   TEXT,
    ram   TEXT,
    os    TEXT
);

CREATE TABLE IF NOT EXISTS runs (
    id             INTEGER PRIMARY KEY,
    machine_id     INTEGER NOT NULL REFERENCES machines(id),
    started_at     TEXT NOT NULL,
    compiler_flags TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS results (
    id         INTEGER PRIMARY KEY,
    run_id     INTEGER NOT NULL REFERENCES runs(id),
    benchmark  TEXT NOT NULL,
    algorithm  TEXT NOT NULL,
    input_size INTEGER NOT NULL,
    repetition INTEGER NOT NULL,
    time_ms    REAL NOT NULL
);
'@

# ---------- Results ----------
New-IfMissing "results\.gitkeep" ""

# ---------- Docs ----------
New-IfMissing "docs\architecture.md" @'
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
'@

# ---------- Root files ----------
New-IfMissing ".gitignore" @'
*.exe
*.o
*.db
__pycache__/
'@

New-IfMissing "README.md" @'
# BenchLab

A laptop benchmarking tool. A C engine times algorithms, a Python controller runs the experiments, and SQLite stores the results.

## Structure

    engine/      C benchmark engine
    python/      experiment runner, database access, reports
    Database/    SQLite schema
    results/     exported tables and charts
    docs/        architecture and benchmark rules

## Build

    cd engine
    gcc -Wall -Wextra -std=c11 -O0 main.c sorting.c searching.c matrix.c timer.c -o main

## Status

In development.
'@

Write-Host ""
Write-Host "Done. Existing files were left untouched."

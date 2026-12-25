-- BenchLab database schema

CREATE TABLE IF NOT EXISTS benchmark_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    benchmark_type TEXT NOT NULL,
    target_value INTEGER,
    run_date TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS algorithm_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    benchmark_id INTEGER NOT NULL,
    algorithm_name TEXT NOT NULL,
    execution_time REAL NOT NULL,
    FOREIGN KEY (benchmark_id) REFERENCES benchmark_results(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS laptop_info (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id INTEGER NOT NULL UNIQUE,
    os_version TEXT,
    operating_system TEXT,
    processor TEXT,
    cpu_counts INTEGER,
    python_version TEXT,
    benchmark_id INTEGER NOT NULL,
    cpu_model TEXT NOT NULL,
    ram_size TEXT NOT NULL,
    gpu_model TEXT NOT NULL,
    FOREIGN KEY (benchmark_id) REFERENCES benchmark_results(id) ON DELETE CASCADE
);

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

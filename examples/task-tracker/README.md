# Task Tracker Skill Test

A small dependency-free Python CLI built to exercise this repository's modular
engineering skills.

## Features

- Add tasks with validated titles.
- List all, pending, or completed tasks.
- Complete tasks idempotently.
- Persist tasks to a human-readable JSON file.
- Replace the data file atomically after each mutation.
- Report domain and storage failures without a traceback.

## Architecture

```text
CLI
 ↓
TaskService
 ↓
TaskRepository protocol
 ↓
JsonTaskRepository

Task domain model ← TaskService
```

- `domain.py` owns task invariants and serialization.
- `service.py` owns use cases and filtering.
- `repository.py` owns persistence and atomic replacement.
- `cli.py` owns argument parsing and user-facing output.

The architecture deliberately remains a modular monolith. A framework, database,
dependency-injection container, and generic repository base class would add
complexity without improving this example.

## Run

From this directory:

```powershell
python -m task_tracker --data-file .\tasks.json add "Write tests"
python -m task_tracker --data-file .\tasks.json list
python -m task_tracker --data-file .\tasks.json complete <task-id>
```

Use the `TASK_TRACKER_FILE` environment variable to set a default data file.
Without either option, data is stored in `~/.task-tracker/tasks.json`.

## Test

```powershell
python -m unittest discover -s tests -v
python -m compileall -q task_tracker tests
```

## Design decisions

- Python's standard library keeps the example reproducible without installing
  runtime dependencies.
- IDs and clocks are injected into `TaskService`, which makes unit tests
  deterministic.
- Domain objects are immutable and reject invalid state.
- JSON writes use a temporary file and `os.replace` to avoid partially written
  files.
- Repeating `complete` is safe and preserves the original completion time.

## Known limitation

The JSON repository does not coordinate concurrent writer processes. Atomic
replacement prevents partial files but not lost updates between simultaneous
commands. A real multi-user system should use storage with transactions or add
an explicit cross-process locking strategy.

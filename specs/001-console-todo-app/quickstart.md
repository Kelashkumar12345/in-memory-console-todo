# Quickstart: In-Memory Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-02

## Prerequisites

- Python 3.13 or higher
- UV package manager (for dependency management)

## Setup

### 1. Clone and Navigate

```bash
cd todo-app
```

### 2. Create Virtual Environment with UV

```bash
uv venv
```

### 3. Activate Virtual Environment

**Windows (PowerShell)**:
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD)**:
```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux**:
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
uv pip install -e .
```

Or for development (includes pytest):
```bash
uv pip install -e ".[dev]"
```

## Running the Application

### Option 1: Direct Python Execution

```bash
python -m src.main
```

### Option 2: Using the Entry Point (after installation)

```bash
todo
```

## Expected Output

```
========================================
         TODO APPLICATION
========================================

1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit

Enter your choice (1-6):
```

## Quick Test

1. Select `1` (Add Todo)
2. Enter: `Buy groceries`
3. Select `2` (View Todos)
4. Verify your todo appears with ID 1

## Running Tests

```bash
pytest
```

Or with verbose output:
```bash
pytest -v
```

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── todo.py          # Todo dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_service.py  # Business logic
│   └── cli/
│       ├── __init__.py
│       └── menu.py          # CLI menu system
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   └── test_todo_service.py
│   └── integration/
│       └── test_cli.py
├── specs/
│   └── 001-console-todo-app/
├── pyproject.toml
└── README.md
```

## Troubleshooting

### "Python not found"

Ensure Python 3.13+ is installed and in your PATH:
```bash
python --version
```

### "UV not found"

Install UV:
```bash
pip install uv
```

Or via pipx:
```bash
pipx install uv
```

### "Module not found"

Ensure you've installed the package:
```bash
uv pip install -e .
```

### Tests failing

Ensure dev dependencies are installed:
```bash
uv pip install -e ".[dev]"
```

## Next Steps

After setup, you can:
1. Run the app and add some todos
2. Explore the code starting with `src/main.py`
3. Read the service contract in `specs/001-console-todo-app/contracts/`
4. Run tests to see the expected behavior

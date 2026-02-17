# Dependency Injection System

A simple Dependency Injection (DI) system inspired by FastAPI's `Depends`.

## What is it?

A framework for automatically resolving dependencies between functions. Instead of manually passing dependencies, define them as default parameters with `Depends()`.

## Files

- **depends.py** - Core implementation with `Depends` class and `resolve()` function
- **main.py** - FastAPI application with DI
- **example.py** - Standalone example for testing

## Setup

```bash
uv sync
```

## Usage

### With FastAPI (main.py)
```bash
uv run uvicorn main:app --reload
curl http://localhost:8000/users/1
```

### Standalone (example.py)
```bash
uv run python example.py
```

Output shows the dependency chain:
```
→ handle_request()
  → get_db()
    → get_config()
  ✔ config = {...}
✔ db = InMemoryDB()
'Max'
```

## How it works

1. `resolve()` inspects the function
2. Finds parameters with `Depends()` as default
3. Recursively resolves dependencies
4. Calls function with resolved values

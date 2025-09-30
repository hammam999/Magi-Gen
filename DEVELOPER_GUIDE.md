# Magi-Gen Developer Guide

This guide provides information for developers who want to contribute to the Magi-Gen project.

## Project Structure

The project is organized into the following main directories:

```
. Magi-Gen/
├── src/ ...................... # Main source code
│   ├── agents/ ............... # AI agent logic
│   ├── generator/ ............ # File generation utilities
│   ├── memory/ ............... # Long-term memory (Vector DB)
│   ├── ui/ ................... # PyQt6 user interface
│   └── utils/ ................ # Helper utilities (config, logger)
├── tests/ .................... # Pytest tests
├── .env.example .............. # Example environment file
├── main.py ................... # Application entry point
└── requirements.txt .......... # Python dependencies
```

## Core Components

### 1. UI (`src/ui`)

-   **`main_window.py`**: Defines the main application window, its layout, and widgets.
-   It communicates with the backend via a `QThread` to keep the UI responsive.

### 2. Agent Worker (`src/agents/agent_worker.py`)

-   This class acts as a bridge between the UI and the AI system.
-   It runs in a separate `QThread` and emits signals (`pyqtSignal`) to update the UI with progress, generated files, or errors.

### 3. Agent System (`src/agents/gemini_agent_system.py`)

-   This is the core of the AI logic.
-   It does **not** use a formal agent framework like AutoGen but instead simulates a multi-agent workflow through a series of sequential calls to the Gemini API.
-   The workflow consists of three main phases:
    1.  **Planning Phase**: Analyzes the user's plan and creates a structured JSON representation.
    2.  **Generation Phase**: Generates the content for all Task-Magic files based on the structured plan.
    3.  **Refinement Loop**: A `Critic` agent reviews the generated files and a `Generator` agent improves them based on the feedback. This loop continues until the files are approved.

### 4. Memory (`src/memory/vector_store.py`)

-   Implements long-term memory using a FAISS vector database.
-   After a successful generation, the project plan and its output are stored as vector embeddings.
-   When a new project starts, the system searches for similar past projects to provide the AI with few-shot examples, improving the quality of the output (RAG).

## Development Setup

Follow the instructions in the `USER_GUIDE.md` to set up the basic environment. For development, you will also need the testing and linting tools.

```bash
# Install all dependencies, including development ones
pip install -r requirements.txt
```

## Running Tests

Due to issues with the current execution environment, UI tests are not available. However, you can run tests for the backend logic:

```bash
# Make sure your virtual environment is activated
.venv/bin/pytest tests/
```

## Coding Style

This project uses `black` for code formatting and `flake8` for linting. Please format your code before committing.

```bash
# Format code
.venv/bin/black src/ tests/

# Check for style issues
.venv/bin/flake8 src/ tests/
```

## How to Contribute

1.  Fork the repository.
2.  Create a new branch for your feature or bug fix.
3.  Make your changes and add tests for them.
4.  Ensure all tests pass and the code is formatted.
5.  Submit a pull request.

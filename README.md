# AI Agent

A custom AI coding agent built with Python. It uses an LLM to interpret user instructions and interact with files and Python scripts through a set of predefined tools.

## Features

- **File Management:** List directory contents, inspect files, and create or overwrite files.
- **Python Execution:** Run Python scripts and capture their output.
- **Tool Calling:** Uses LLM function calling to select and execute tools based on user instructions.
- **Verbose Mode:** Display additional information about prompts, token usage, tool calls, and execution results.

## Available Tools

| Tool | Description |
|---|---|
| `get_files_info` | Lists files and directories, including their sizes. |
| `get_file_content` | Reads the contents of a file. |
| `run_python_file` | Executes a Python script with optional arguments. |
| `write_file` | Creates or overwrites files. |

## Technology Stack

- Python 3.11+
- OpenAI Python SDK
- OpenRouter API
- python-dotenv
- uv

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Rubic31/ai-agent.git
   cd ai-agent
   ```

2. Install dependencies:

   ```bash
   uv sync
   ```

3. Configure environment variables:

   Copy the example environment file and rename it to `.env`:

   ```bash
   cp .env.example .env
   ```

   Add your OpenRouter API key to the `.env` file:

   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```


## Configuration

The agent's working directory is configured in `constants.py`:

```python
WORKING_DIRECTORY = "./calculator"
```

In this project, `./calculator` is used as the working directory. You can easily change it to another directory by modifying this value in `constants.py`.

The agent's file-related tools operate within the configured working directory.

## Usage

Run the agent by providing a prompt:

```bash
uv run python main.py "List the files in the current directory"
```

Other examples:

```bash
# Read a file
uv run python main.py "Read the contents of main.py"

# Create a Python file
uv run python main.py "Create a hello.py file that prints Hello World"

# Execute a Python file
uv run python main.py "Run hello.py"
```

### Verbose Mode

Use the `--verbose` flag to display additional execution details:

```bash
uv run python main.py "List the files in the current directory" --verbose
```

## Project Structure

```text
ai-agent/
├── functions/               # Available agent tools
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   └── write_file.py
├── tests/                   # Tests
├── .env.example             # Example environment variables
├── .gitignore
├── call_function.py         # Tool registration and execution
├── constants.py             # Project configuration
├── main.py                  # Agent entry point
├── prompts.py               # Agent instructions
├── pyproject.toml            # Project dependencies and metadata
├── uv.lock                  # Dependency lock file
└── README.md
```

## Acknowledgements

This project was developed as part of the **Boot.dev** backend development curriculum.

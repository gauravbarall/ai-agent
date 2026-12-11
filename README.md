
# AI Coding Agent

A Python-based AI coding agent developed as part of the Boot.dev Backend Development course.

The agent uses an LLM through the OpenRouter API to interact with a local calculator project. It can inspect files, read source code, execute Python files, and modify files using function calling.

## Features

- **List files and directories:** Inspect files and directories within the configured working directory.
- **Read file contents:** Read source code and other file contents.
- **Execute Python files:** Run Python scripts with optional command-line arguments.
- **Write or overwrite files:** Create new files or modify existing ones.
- **Agent loop:** Maintain conversation history and iteratively use tool results to complete tasks.
- **Token usage tracking:** Accumulate prompt, completion, and total token usage across LLM requests.
- **Verbose mode:** Display function calls, their arguments, and execution results.

## Tech Stack

- Python
- OpenAI Python SDK
- OpenRouter API
- uv (Python package and project management)

## Project Structure

```text
ai-agent/
├── calculator/
│   ├── main.py
│   ├── tests.py
│   └── pkg/
│       └── calculator.py
│       └── render.py
│       └── test.py
├── functions/
│   ├── __init__.py
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── run_python_file.py
│   └── write_file.py
├── call_function.py
├── config.py
├── main.py
├── prompts.py
├── test_get_files_info.py
├── test_get_file_content.py
├── test_run_python_file.py
├── test_write_file.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Prerequisites

- Python
- uv
- An OpenRouter API key
- An active internet connection

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/gauravbarall/ai-agent.git
cd ai-agent
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure the API key

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual OpenRouter API key.

Never commit your `.env` file or expose your API key publicly.

## Usage

Run the agent with a prompt:

```bash
uv run main.py "Explain how the calculator works."
```

Enable verbose output to see function calls, arguments, and results:

```bash
uv run main.py --verbose "Inspect the calculator files and explain their functionality."
```

You can also ask the agent to perform operations:

```bash
uv run main.py "List the files in the calculator directory."
```

```bash
uv run main.py "Read the contents of main.py."
```

```bash
uv run main.py "Run the calculator tests."
```

```bash
uv run main.py "Create a file named example.txt containing Hello World."
```

The agent operates within its configured working directory, which is currently set to `./calculator`.

## Running the Tests

The project includes test scripts for the filesystem functions.

Run them from the project root:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
```

## How It Works

1. The user submits a request through the command line.
2. The LLM receives the system prompt, user message, and available function declarations.
3. The LLM decides which function to call and provides its arguments.
4. The Python application executes the requested function.
5. The function result is added to the conversation history.
6. The updated conversation is sent back to the LLM.
7. This process continues until the LLM provides a final response or the iteration limit is reached.

For now, the agent supports a maximum of 20 LLM iterations per request.

## Security Considerations

This is a learning project, not a production-grade secure execution environment.

Although filesystem operations use a configured working directory, executing Python files can still access resources permitted to the operating-system user. The working-directory restriction does not provide complete isolation or sandboxing.

Only use the agent with code and files you trust.


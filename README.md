# minimal

A minimal agentic Claude API client that outputs executable bash scripts.

## Overview

`minimal` is a self-looping AI agent. It receives a prompt, outputs a bash script to accomplish a step of the task, then calls itself again with the next step until the task is complete.

## Installation

```bash
pip install -e .
```

## Usage

### Basic

```bash
export ANTHROPIC_API_KEY="your-api-key"
minimal "create a hello world python script" | bash
```

### With context files

```bash
minimal "refactor this code" main.py utils.py | bash
```

### Custom system prompt

```bash
minimal "your prompt" -s custom_prompt.txt | bash
```

## Docker

Build and run in a container:

```bash
export ANTHROPIC_API_KEY="your-api-key"
./run.sh
# Inside container:
minimal "your task" | bash
```

## How it works

1. User provides a prompt (and optionally context files)
2. Agent outputs a bash script to accomplish one step
3. Script ends with `exec minimal "next step" | bash` to continue
4. Loop repeats until task is complete
5. Agent uses `memory.md` to track state between calls

## Environment variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ANTHROPIC_API_KEY` | API key for Claude | required |
| `MINIMAL_VERBOSE` | Output response to stderr | `0` (Docker: `1`) |

## Files

- `minimal/main.py` - CLI entrypoint
- `system_prompt.txt` - Default agent instructions
- `Dockerfile` - Ubuntu-based container
- `run.sh` - Build and run Docker container

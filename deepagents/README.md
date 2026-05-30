# Deep Coding Agent (deepagents)

A simple coding agent — Claude Code style — built with LangChain's
[`deepagents`](https://github.com/langchain-ai/deepagents) library.

It can read files, write/create files, list directories, and run shell commands,
and it uses deepagents' built-in planning (todos) and agent loop.

## Files

| File | Description |
|------|-------------|
| `main.py` | Entry point — interactive terminal chat |
| `agent.py` | Builds the deep agent (instructions + model + tools) |
| `tools.py` | File and shell tools (read/write/list/run) |
| `config.py` | Loads env and builds the LLM |
| `.env.example` | LLM connection settings (API key + base URL) |
| `requirements.txt` | Dependencies |

## Install

```bash
pip install -r requirements.txt
```

## Configure

Copy `.env.example` to `.env` and fill in the values:

```bash
copy .env.example .env   # Windows
```

- `OPENAI_API_KEY` — API key for your OpenAI-compatible provider
- `OPENAI_BASE_URL` — base URL (for proxies / compatible providers)
- `OPENAI_MODEL` — model name (e.g. `gpt-4o`)
- `AGENT_WORKDIR` — (optional) directory the agent works in (default: current)

## Run

```bash
python main.py
```

Then chat in the terminal. Example: `Create a hello.py that prints Hello and run it.`
Type `exit` to quit.

> ⚠️ Note: the `run_command` tool executes real shell commands on your machine.
> Run the agent only in a directory you trust.

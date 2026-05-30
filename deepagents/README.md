# Deep Coding Agent (deepagents)

A simple coding agent — **Claude Code style** — built with LangChain's
[`deepagents`](https://github.com/langchain-ai/deepagents) library.

It works on **real files** on disk: it can explore a project, read/write/edit
code, search with glob/grep, run shell commands, plan multi‑step tasks with a
todo list, and delegate sub‑tasks to sub‑agents. The chat runs interactively in
the terminal with live progress (it prints each tool call as it happens).

The model is **OpenAI‑compatible** and configured entirely through `.env`
(API key + base URL), so it also works with proxies / compatible providers
(e.g. MetisAI, OpenRouter, etc.).

---

## Project structure

| File | Description |
|------|-------------|
| `main.py` | Entry point — interactive terminal chat (with streaming progress) |
| `agent.py` | Builds the deep agent: system prompt + model + tools + filesystem backend |
| `tools.py` | Custom `run_command` shell tool (file tools come from deepagents) |
| `config.py` | Loads `.env`, resolves `WORKDIR`, builds the LLM |
| `.env.example` | Connection settings (API key, base URL, model) |
| `requirements.txt` | Dependencies |

---

## Tools available to the agent

| Tool | Purpose |
|------|---------|
| `write_todos` | Plan multi‑step tasks (todo list) |
| `task` | Delegate a sub‑task to an independent **sub‑agent** |
| `ls` | List files and folders |
| `glob` | Find files by pattern (e.g. `**/*.py`) |
| `grep` | Search text inside files |
| `read_file` | Read a file's content |
| `write_file` | Create / overwrite a file |
| `edit_file` | Make a focused edit to part of a file |
| `run_command` | Run a shell command (install, test, execute scripts) |
| `execute` | deepagents' built‑in shell execution |

> The file tools (`ls`/`glob`/`grep`/`read_file`/`write_file`/`edit_file`) run on a
> real‑filesystem backend (`FilesystemBackend`) rooted at `WORKDIR`, so they act
> on actual files on disk — consistent with `run_command`.

---

## Install

From the project root, with the virtual environment active:

```powershell
# create & activate venv (first time only)
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt
```

## Configure

Copy `.env.example` to `.env` and fill in the values (the agent reads `.env`,
not `.env.example`):

```powershell
copy .env.example .env   # Windows
```

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | API key for your OpenAI‑compatible provider |
| `OPENAI_BASE_URL` | Base URL (for proxies / compatible providers) |
| `OPENAI_MODEL` | Model name (e.g. `gpt-4o`, `gpt-4o-mini`) |
| `AGENT_WORKDIR` | *(optional)* directory the agent works in (default: current folder) |

> 💡 Tip: set `AGENT_WORKDIR=./sandbox` to keep generated files in one place
> instead of cluttering the project folder.

## Run

```powershell
cd deepagents
python main.py
```

Then chat in the terminal. While the agent works it prints each tool call,
e.g. `🔧 write_file({...})`. Type `exit` (or `quit` / `q`) to leave.

---

## Example tasks to try

```
Create a fib.py that computes the n-th Fibonacci number, then run it for n=10.
```
```
Explore this folder with ls and summarize what each Python file does.
```
```
Use grep to find everywhere os.getenv is used.
```
```
Create a small Flask API with a /hello endpoint, make a requirements file,
install it, run the server, and test it with curl.
```
```
Refactor fib.py from recursive to iterative and make sure it still works.
```

---

## Notes & troubleshooting

- **Run from inside the `deepagents` folder** (`cd deepagents` first). The modules
  import each other flatly (`from config import ...`), so they must be run from
  here.
- **VS Code import warnings?** Point the editor to the venv interpreter:
  `Ctrl+Shift+P` → *Python: Select Interpreter* → `.venv`.
- **Request timeout:** the model is configured with `timeout=60` and
  `max_retries=1`, so a stuck request fails fast with a clear error instead of
  hanging forever.
- ⚠️ **Security:** `run_command` / `execute` run real shell commands on your
  machine, and file tools write real files. Only run the agent in a directory
  you trust.

"""Build the deep coding agent (instructions + model + tools)."""

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend

from config import WORKDIR, build_model
from tools import TOOLS

# Instructions (system prompt) for the coding agent
INSTRUCTIONS = """You are a helpful coding assistant, similar to Claude Code.

You help the user with software engineering tasks: writing code, fixing bugs,
explaining code, and running commands. Follow these rules:

- Use `ls`, `glob`, and `grep` to explore the project structure and find code.
- Use `read_file` to inspect existing files before changing them.
- Use `write_file` to create files and `edit_file` to make focused edits.
- Use `run_command` to run tests, install packages, or execute scripts.
- Plan multi-step tasks with the `write_todos` tool before starting.
- Be concise and explain what you did after finishing.
"""


def build_agent():
    """Create the deep agent with planning + real-filesystem tools + our shell tool."""
    model = build_model()
    # Backend = real disk, so read_file/write_file/edit_file/ls/glob/grep act on
    # actual files in WORKDIR (consistent with run_command).
    backend = FilesystemBackend(root_dir=str(WORKDIR), virtual_mode=False)
    return create_deep_agent(
        tools=TOOLS,
        system_prompt=INSTRUCTIONS,
        model=model,
        backend=backend,
    )

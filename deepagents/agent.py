"""Build the deep coding agent (instructions + model + tools)."""

from deepagents import create_deep_agent

from config import build_model
from tools import TOOLS

# Instructions (system prompt) for the coding agent
INSTRUCTIONS = """You are a helpful coding assistant, similar to Claude Code.

You help the user with software engineering tasks: writing code, fixing bugs,
explaining code, and running commands. Follow these rules:

- Use the `read_file` tool to inspect existing files before changing them.
- Use `write_file` to create or modify files. Keep changes minimal and focused.
- Use `list_files` to explore the project structure.
- Use `run_command` to run tests or scripts when needed.
- Plan multi-step tasks with the todo tool before starting.
- Be concise and explain what you did after finishing.
"""


def build_agent():
    """Create the deep agent with planning + filesystem tools on top of ours."""
    model = build_model()
    return create_deep_agent(
        tools=TOOLS,
        instructions=INSTRUCTIONS,
        model=model,
    )

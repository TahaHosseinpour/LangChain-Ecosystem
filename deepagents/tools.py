"""Custom tools for the coding agent.

File tools (read_file / write_file / edit_file / ls / glob / grep) are provided
by deepagents itself on the real-filesystem backend (configured in agent.py).
Here we only add a shell command runner.
"""

import subprocess

from langchain_core.tools import tool

from config import WORKDIR


@tool
def run_command(command: str) -> str:
    """Run a shell command in the working directory and return its output.

    Use this to run tests, install packages, or execute scripts.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=str(WORKDIR),
            capture_output=True,
            text=True,
            timeout=120,
        )
        out = (result.stdout or "") + (result.stderr or "")
        return out.strip() or f"(no output, exit code {result.returncode})"
    except Exception as exc:  # noqa: BLE001
        return f"ERROR running command: {exc}"


# Custom tools exposed to the agent (file tools come from deepagents' backend)
TOOLS = [run_command]
